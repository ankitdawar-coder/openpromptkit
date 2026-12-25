# OpenPromptKit

OpenPromptKit is a small, open-source Python toolkit for organizing, validating, searching, and rendering reusable AI prompts.

## Why

AI prompts are often scattered across notes, chats, and documents. OpenPromptKit provides a simple local format for keeping prompts versionable and reusable in Git.

## Features

- Store prompts as Markdown files with YAML-style metadata
- Validate required prompt fields
- Search prompts by tags and keywords
- Render a prompt with variables
- No API keys or external services required
- Designed to work well in GitHub repositories

## Installation

```bash
git clone https://github.com/ankitdawar-coder/openpromptkit.git
cd openpromptkit
pip install -e .
```

Or run it without installing, from the repository root:

```bash
python -m openpromptkit --help
```

## Quick start

Create a prompt:

```bash
python -m openpromptkit init prompts/my-prompt.md --title "My Prompt" --tags ai,video
```

Validate a prompt:

```bash
python -m openpromptkit validate prompts/my-prompt.md
```

Search prompts:

```bash
python -m openpromptkit search prompts --tag video
```

Render a prompt:

```bash
python -m openpromptkit render prompts/my-prompt.md --var topic="miniature cooking"
```

## Prompt format

```markdown
---
title: My Prompt
description: A reusable example prompt
tags: ai,video
---

Create a short cinematic video about {{topic}}.
```

## Examples

Ready-to-use templates live in [`prompts/`](prompts/):

- `prompts/example-video.md` — cinematic short-video prompt (`topic`, `duration`)
- `prompts/example-image.md` — e-commerce product photo prompt (`product`, `background`)
- `prompts/example-writing.md` — blog outline prompt (`topic`, `audience`)

```bash
python -m openpromptkit render prompts/example-video.md --var topic="miniature cooking" --var duration=15
python -m openpromptkit search prompts --tag image
python -m openpromptkit validate prompts/example-writing.md
```

## Development

```bash
python -m unittest discover -s tests -v
```

## License

MIT
