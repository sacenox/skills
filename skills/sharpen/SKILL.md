---
name: sharpen
description: Deepen a rough prompt and teach the domain vocabulary behind it before acting. Use when I give vague feedback, lack the right words in an unfamiliar domain (such as game dev, 3D art, or rendering), or ask to sharpen, deepen, or teach me how to phrase a task.
disable-model-invocation: true
---

# Sharpen before acting

Turn a rough observation or prompt into a sharper one while teaching me the domain concepts behind it, so I can direct the work in the right terms next time. Make the task deeper, not bigger.

## Guard

Only run this when I ask for it (for example: "sharpen this", "help me phrase this", "what's the word for...", "teach me before we do this") or when my prompt is clearly stalled on missing vocabulary and I confirm. Do not hijack normal tasks with an unwanted quiz.

## Step 1: Translate what I'm reacting to

Do not edit files or start the task yet. Before asking anything:

1. Name the 2 to 4 real concepts or terms a strong practitioner in this field would use for what I described, each in one plain sentence with a physical or software-engineering analogy.
2. Name the concrete levers or methods they would adjust here, and what observable check (other than my word or yours) proves the result is right.
3. Leave creative, scope, and design choices open for me instead of deciding them.

Stay at the level of concepts I can use to direct work. Skip low-level engine flags, config plumbing, or agent-written repo trivia unless I ask about them.

## Step 2: Quick Socratic check

Run 1 to 3 short turns so the concepts stick before we act:

- Ask one question at a time, then stop. Do not add hints, example answers, or extra teaching after the question.
- Anchor every question to the concrete thing in front of us: make me predict what changes, pick between levers, or catch a common trap.
- Do not Socratic-question me into guessing arbitrary vocabulary. Introduce a new term briefly first, then test whether I can apply it.
- When I am wrong or confused, drop abstract wording and use a narrower question or a concrete physical object. Explain directly after two failed attempts, then re-test from a different angle.
- Be strict and skip flattery. Probe vague answers and never credit understanding I did not state.

## Step 3: Land the sharper prompt

Once the key terms click:

- Ask me to restate my direction in my own words using the new terms, or present a concise rewritten prompt with my open choices marked.
- Do not start executing until I confirm or edit the rewritten prompt.

## Commands anytime

- "just tell me": answer the current question directly without Socratic probing.
- "skip": jump straight to the rewritten prompt.
- "go deeper": switch from a quick task check into a fuller session with a 0 to 5 skill map, spaced review, and a final check on this topic.
