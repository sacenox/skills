---
name: openrouter
description: Call OpenRouter with the user's OPENROUTER_API_KEY to run a one-shot prompt on another model family (such as GPT, Claude, DeepSeek, or Qwen), or to generate and edit images with non-Google models (such as Flux) or when no built-in image generator is available. Prefer an agent's built-in image generator when covered by the user's subscription (such as Antigravity's image-generator on Google AI Ultra).
---

# Call OpenRouter with one script

`scripts/openrouter.py` covers the whole job with the standard library: list models, ask a model, and make or edit images. Use it instead of writing `curl` calls. It reads `OPENROUTER_API_KEY` from the environment. Never print the key, and never pass it as an argument.

When your agent already has a built-in image generator covered by the user's subscription, such as Antigravity's `image-generator` subagent on Google AI Ultra, use that first for images. Reach for this script when you need a non-Google model (such as Flux, GPT, Claude, DeepSeek, or Qwen), a second opinion from another model family, or anything that names OpenRouter.

Set `S` to `scripts/openrouter.py` inside this skill's folder.

## Pick the model from the live list

Model ids change every few weeks. Don't guess one. List them, filtered by a substring of the id:

```bash
python3 -I $S models text gemini
python3 -I $S models image flux
```

- `models text` prints the id, the context length, and the price in dollars per million input and output tokens.
- `models image` prints the id, the inputs it takes, and every parameter it accepts with the allowed values, such as `aspect_ratio=1:1,16:9 n=1-1 resolution=1K,2K`. A model with `image` in its inputs can edit.

Pick the cheapest model that does the job, unless the user names one. In late 2026, `google/gemini-3.1-flash-lite` is a cheap text model and `black-forest-labs/flux-3-image-klein` makes an image for about $0.009.

## Ask a model

```bash
python3 -I $S ask google/gemini-3.1-flash-lite --system "Answer tersely." "What is a monad?"
python3 -I $S ask MODEL --ref shot.png "What is wrong with this layout?"
python3 -I $S ask MODEL < prompt.md
```

The reply goes to stdout. The prompt comes from the arguments, or from stdin when there are none. Use stdin for long prompts.

## Make or edit an image

```bash
python3 -I $S image black-forest-labs/flux-3-image-klein assets/mushroom --json '{"aspect_ratio":"16:9"}' "a red pixel-art mushroom on white"
python3 -I $S image MODEL assets/mushroom-blue --ref assets/mushroom.jpg "make the mushroom blue"
```

- The second argument is the output path without an extension. The script adds the extension from the returned type and prints each path it wrote. With `n` above 1, the files are `NAME-1.ext`, `NAME-2.ext`, and so on.
- `--ref FILE` sends an input image. Repeat it for several references.
- Read the image file to check the result before you show it to the user.

## Pass any other field with `--json`

`--json` merges a JSON object into the request body. Use it for everything the flags don't cover.

- Images go to `POST /api/v1/images`. Common fields are `aspect_ratio`, `resolution`, `n`, `seed`, `quality`, `output_format`, and `background` (`transparent` needs png or webp). Use only the values `models image` lists for that model.
- Text goes to `POST /api/v1/chat/completions`. Common fields are `temperature`, `max_tokens`, `reasoning`, and `response_format`.

## Read the cost and the errors

- The script prints `cost $0.009000` to stderr after each call.
- On failure it prints the provider's error as is and exits 1. A 400 such as `n: must be exactly 1` names the parameter to fix. Fix it and run again.
