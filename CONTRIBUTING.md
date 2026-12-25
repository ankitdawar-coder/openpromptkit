# Contributing to OpenPromptKit

Thanks for your interest! Contributions are welcome.

## Getting started

```bash
git clone https://github.com/ankitdawar-coder/openpromptkit.git
cd openpromptkit
python -m unittest discover -s tests -v
```

## Adding a prompt template

Add a Markdown file under `prompts/` with `title`, `description`, and `tags` metadata, and `{{variable}}` placeholders in the body. Validate it before opening a pull request:

```bash
python -m openpromptkit validate prompts/your-prompt.md
```

## Pull requests

- Keep changes small and focused.
- Add or update tests for code changes.
- Make sure the test suite passes.
