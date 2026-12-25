from pathlib import Path
import re

REQUIRED_FIELDS = ("title", "description", "tags")

def parse_prompt(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text

    parts = text.split("---", 2)
    if len(parts) != 3:
        return {}, text

    metadata = {}
    for line in parts[1].strip().splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip()
    return metadata, parts[2].lstrip()

def create_prompt(path, title, tags=""):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    content = (
        "---\n"
        f"title: {title}\n"
        "description: Add a concise description\n"
        f"tags: {tags}\n"
        "---\n\n"
        "Write your prompt here. Use {{variable}} for reusable values.\n"
    )
    path.write_text(content, encoding="utf-8")
    return path

def validate_prompt(path: Path):
    metadata, body = parse_prompt(path)
    errors = []
    for field in REQUIRED_FIELDS:
        if not metadata.get(field):
            errors.append(f"Missing metadata field: {field}")
    if not body.strip():
        errors.append("Prompt body is empty.")
    return not errors, errors

def search_prompts(directory: Path, tag=None, keyword=None):
    results = []
    for path in sorted(directory.rglob("*.md")):
        try:
            metadata, body = parse_prompt(path)
        except UnicodeDecodeError:
            continue
        if tag:
            tags = [t.strip().lower() for t in metadata.get("tags", "").split(",")]
            if tag.lower() not in tags:
                continue
        if keyword:
            haystack = (metadata.get("title", "") + " " + body).lower()
            if keyword.lower() not in haystack:
                continue
        results.append(str(path))
    return results

def render_prompt(path: Path, variables):
    _, body = parse_prompt(path)
    missing = []

    def replace(match):
        name = match.group(1).strip()
        if name not in variables:
            missing.append(name)
            return match.group(0)
        return variables[name]

    rendered = re.sub(r"{{\s*([^}]+?)\s*}}", replace, body)
    if missing:
        raise ValueError("Missing variables: " + ", ".join(sorted(set(missing))))
    return rendered.strip()
