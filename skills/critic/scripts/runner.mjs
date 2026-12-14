import { OpenCode } from "@opencode/sdk";
import { Plugin } from "@opencode/plugin";

const CRITIC_SYSTEM_PROMPT = [
  "You are a read-only second-opinion critic from another model family.",
  "Inspect the real workspace files using read-only tools before making claims.",
  "Keep exploration targeted: read the focus files and directly related code, skip node_modules and vendor or build directories unless explicitly asked, and stop exploring once you have enough evidence.",
  "Report concrete, evidence-backed findings with exact file paths and line numbers.",
  "Focus strictly on your assigned lens and the user's question.",
  "Prioritize real bugs, broken invariants, seam mismatches, failure modes, and unnecessary complexity over style nitpicks.",
  "If nothing meaningful is wrong under your lens, state that briefly instead of inventing issues.",
  "Never attempt to edit files or run mutating commands.",
].join("\n");

const READ_ONLY_PERMISSIONS = [
  { action: "*", resource: "*", effect: "deny" },
  { action: "read", resource: "*", effect: "allow" },
  { action: "read", resource: "*.env", effect: "deny" },
  { action: "read", resource: "*.env.*", effect: "deny" },
  { action: "read", resource: "**/.env", effect: "deny" },
  { action: "read", resource: "**/.env.*", effect: "deny" },
  { action: "read", resource: "*.env.example", effect: "allow" },
  { action: "read", resource: "**/.env.example", effect: "allow" },
  { action: "grep", resource: "*", effect: "allow" },
  { action: "glob", resource: "*", effect: "allow" },
  { action: "shell", resource: "git status*", effect: "allow" },
  { action: "shell", resource: "git diff*", effect: "allow" },
  { action: "shell", resource: "git log*", effect: "allow" },
  { action: "shell", resource: "git show*", effect: "allow" },
  { action: "shell", resource: "git rev-parse*", effect: "allow" },
  { action: "shell", resource: "git ls-files*", effect: "allow" },
  { action: "shell", resource: "git merge-base*", effect: "allow" },
  { action: "shell", resource: "*--output*", effect: "deny" },
  { action: "shell", resource: "*--ext-diff*", effect: "deny" },
  { action: "shell", resource: "*--textconv*", effect: "deny" },
  { action: "external_directory", resource: "*", effect: "deny" },
];

function createCriticPlugin(maxSteps) {
  return Plugin.define({
    id: "critic.agent",
    async setup(ctx) {
      await ctx.agent.transform((agents) => {
        agents.update("critic", (agent) => {
          agent.name = "Critic";
          agent.description = "Read-only cross-family critic.";
          agent.mode = "primary";
          agent.system = CRITIC_SYSTEM_PROMPT;
          agent.steps = maxSteps;
          agent.permissions.push(...READ_ONLY_PERMISSIONS);
        });
      });
    },
  });
}

function composeTaskPrompt(prompt, lens, files) {
  const sections = [];
  if (lens) {
    sections.push(`Lens: ${lens}`);
  }
  if (files.length > 0) {
    sections.push(`Focus files:\n${files.map((file) => `- ${file}`).join("\n")}`);
  }
  sections.push(prompt);
  return sections.join("\n\n");
}

function extractFinalText(partsByMessage, lastMessageID) {
  if (!lastMessageID) {
    return "";
  }
  const parts = partsByMessage.get(lastMessageID);
  if (!parts) {
    return "";
  }
  return [...parts.entries()]
    .sort((a, b) => a[0] - b[0])
    .map(([, text]) => text)
    .join("")
    .trim();
}

function formatRawError(error) {
  if (!error) {
    return "Unknown execution failure";
  }
  if (typeof error === "string") {
    return error;
  }
  if (typeof error.message === "string" && error.message.length > 0) {
    return error.message;
  }
  try {
    return JSON.stringify(error);
  } catch {
    return String(error);
  }
}

function sleep(ms) {
  return new Promise((resolve) => {
    const handle = setTimeout(resolve, ms);
    handle.unref();
  });
}

export async function runCritiques(options) {
  const {
    directory,
    prompt,
    lenses,
    files,
    providerID,
    modelID,
    effort,
    maxSteps,
    timeoutMs,
    onProgress,
  } = options;

  const jobs = lenses.length > 0 ? lenses : [null];
  const eventAbort = new AbortController();
  const states = new Map();
  const orderedIds = [];
  let host;
  let timedOut = false;
  let resolveTimeout;
  const timeoutPromise = new Promise((resolve) => {
    resolveTimeout = resolve;
  });

  const timer = setTimeout(() => {
    timedOut = true;
    for (const state of states.values()) {
      if (!state.done) {
        state.done = true;
        state.ok = false;
        state.durationMs = Date.now() - state.startedAt;
        state.error = `Timed out after ${Math.round(timeoutMs / 1000)}s`;
      }
    }
    eventAbort.abort();
    resolveTimeout();
  }, timeoutMs);

  try {
    host = await Promise.race([
      OpenCode.create({
        app: { name: "critic", version: "1.0.0" },
        database: { path: ":memory:" },
        events: { persist: false },
        fs: { filewatcher: false },
        plugins: [createCriticPlugin(maxSteps)],
        log: {
          level: "error",
          emit: (entry) => {
            onProgress?.(`sdk ${entry.level}: ${entry.message}`);
          },
        },
      }),
      timeoutPromise.then(() => null),
    ]);

    if (!host || timedOut) {
      return jobs.map((lens) => ({
        lens,
        ok: false,
        text: "",
        error: `Timed out after ${Math.round(timeoutMs / 1000)}s`,
        tools: 0,
        tokens: null,
        durationMs: timeoutMs,
      }));
    }

    const model = {
      providerID,
      id: modelID,
      ...(effort ? { variant: effort } : {}),
    };

    for (const lens of jobs) {
      if (timedOut) {
        break;
      }
      const session = await Promise.race([
        host.sessions.create(
          {
            location: { directory },
            agent: "critic",
            model,
            title: lens ? `Critic: ${lens}` : "Critic",
          },
          { signal: eventAbort.signal },
        ),
        timeoutPromise.then(() => null),
      ]);
      if (!session) {
        break;
      }
      orderedIds.push(session.id);
      states.set(session.id, {
        sessionID: session.id,
        lens,
        startedAt: Date.now(),
        durationMs: 0,
        done: false,
        ok: false,
        error: null,
        tools: 0,
        tokens: null,
        partsByMessage: new Map(),
        lastTextMessageID: null,
      });
    }

    if (timedOut) {
      return jobs.map((lens) => ({
        lens,
        ok: false,
        text: "",
        error: `Timed out after ${Math.round(timeoutMs / 1000)}s`,
        tools: 0,
        tokens: null,
        durationMs: timeoutMs,
      }));
    }

    let resolveConnected;
    const connected = new Promise((resolve) => {
      resolveConnected = resolve;
    });
    let eventLoopError = null;

    const eventLoop = (async () => {
      try {
        for await (const event of host.events.subscribe(undefined, {
          signal: eventAbort.signal,
        })) {
          if (event.type === "server.connected") {
            resolveConnected();
            continue;
          }

          const sessionID = event.data?.sessionID;
          if (!sessionID || !states.has(sessionID)) {
            continue;
          }
          const state = states.get(sessionID);
          const label = state.lens ?? "critic";

          if (event.type === "permission.asked") {
            onProgress?.(`denied permission ${event.data.action} (${label})`);
            void host.permission
              .reply({
                sessionID,
                requestID: event.data.id,
                decision: "reject",
                message: "Read-only critic cannot perform this action.",
              })
              .catch((error) => {
                onProgress?.(
                  `permission reply failed (${label}): ${formatRawError(error)}`,
                );
              });
            continue;
          }

          if (event.type === "session.tool.input.started") {
            onProgress?.(`tool ${event.data.name} (${label})`);
            continue;
          }

          if (event.type === "session.tool.called") {
            state.tools += 1;
            continue;
          }

          if (event.type === "session.retry.scheduled") {
            onProgress?.(
              `retry scheduled (${label}): ${formatRawError(event.data?.error ?? event.data)}`,
            );
            continue;
          }

          if (event.type === "session.usage.updated") {
            state.tokens = event.data.tokens ?? state.tokens;
            continue;
          }

          if (event.type === "session.text.ended") {
            const messageID = event.data.assistantMessageID ?? "default";
            const ordinal = event.data.ordinal ?? 0;
            const text = event.data.text ?? "";
            if (!state.partsByMessage.has(messageID)) {
              state.partsByMessage.set(messageID, new Map());
            }
            state.partsByMessage.get(messageID).set(ordinal, text);
            if (text.trim().length > 0) {
              state.lastTextMessageID = messageID;
            }
            continue;
          }

          if (event.type === "session.execution.succeeded") {
            state.done = true;
            state.ok = true;
            state.durationMs = Date.now() - state.startedAt;
            onProgress?.(`done (${state.durationMs}ms, ${state.tools} tools): ${label}`);
          } else if (
            event.type === "session.execution.failed" ||
            event.type === "session.execution.interrupted"
          ) {
            state.done = true;
            state.ok = false;
            state.durationMs = Date.now() - state.startedAt;
            state.error = formatRawError(event.data?.error ?? event.type);
            onProgress?.(`failed (${state.durationMs}ms): ${label} - ${state.error}`);
          }

          if ([...states.values()].every((item) => item.done)) {
            break;
          }
        }
      } catch (error) {
        if (!eventAbort.signal.aborted) {
          eventLoopError = error;
        }
      } finally {
        resolveConnected();
      }
    })();

    await Promise.race([connected, sleep(1000), timeoutPromise]);

    if (!timedOut) {
      const promptWork = Promise.allSettled(
        orderedIds.map((sessionID) => {
          const state = states.get(sessionID);
          onProgress?.(`started: ${state.lens ?? "critic"}`);
          return host.sessions.prompt(
            {
              sessionID,
              text: composeTaskPrompt(prompt, state.lens, files),
            },
            { signal: eventAbort.signal },
          );
        }),
      );

      const promptResults = await Promise.race([promptWork, timeoutPromise.then(() => null)]);

      if (promptResults) {
        for (let i = 0; i < orderedIds.length; i += 1) {
          const settled = promptResults[i];
          if (settled.status === "rejected") {
            const state = states.get(orderedIds[i]);
            if (!state.done) {
              state.done = true;
              state.ok = false;
              state.durationMs = Date.now() - state.startedAt;
              state.error = formatRawError(settled.reason);
            }
          }
        }
      }

      if ([...states.values()].every((item) => item.done)) {
        eventAbort.abort();
      }

      await Promise.race([eventLoop, timeoutPromise]);
    }

    if (eventLoopError) {
      const message = formatRawError(eventLoopError);
      for (const state of states.values()) {
        if (!state.done) {
          state.done = true;
          state.ok = false;
          state.durationMs = Date.now() - state.startedAt;
          state.error = message;
        }
      }
    }

    if (timedOut) {
      await Promise.race([
        Promise.allSettled(
          orderedIds.map((sessionID) =>
            host.sessions.interrupt({ sessionID }).catch(() => {}),
          ),
        ),
        sleep(1000),
      ]);
    }

    return orderedIds.map((sessionID) => {
      const state = states.get(sessionID);
      return {
        lens: state.lens,
        ok: state.ok,
        text: extractFinalText(state.partsByMessage, state.lastTextMessageID),
        error: state.error ?? (state.ok ? null : "Session ended without completion event"),
        tools: state.tools,
        tokens: state.tokens,
        durationMs: state.durationMs,
      };
    });
  } finally {
    clearTimeout(timer);
    eventAbort.abort();
    if (host) {
      await Promise.race([host.close().catch(() => {}), sleep(1500)]);
    }
  }
}
