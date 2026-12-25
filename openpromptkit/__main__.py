import argparse
from pathlib import Path
from .core import create_prompt, validate_prompt, search_prompts, render_prompt

def main():
    parser = argparse.ArgumentParser(description="OpenPromptKit - manage reusable AI prompts")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="Create a prompt template")
    init.add_argument("path")
    init.add_argument("--title", required=True)
    init.add_argument("--tags", default="")

    val = sub.add_parser("validate", help="Validate a prompt file")
    val.add_argument("path")

    search = sub.add_parser("search", help="Search prompt files")
    search.add_argument("directory")
    search.add_argument("--tag")
    search.add_argument("--keyword")

    render = sub.add_parser("render", help="Render a prompt with variables")
    render.add_argument("path")
    render.add_argument("--var", action="append", default=[])

    args = parser.parse_args()

    if args.command == "init":
        path = create_prompt(args.path, args.title, args.tags)
        print(f"Created {path}")
    elif args.command == "validate":
        ok, errors = validate_prompt(Path(args.path))
        if ok:
            print("Valid prompt.")
        else:
            for error in errors:
                print(f"ERROR: {error}")
            raise SystemExit(1)
    elif args.command == "search":
        results = search_prompts(Path(args.directory), args.tag, args.keyword)
        for result in results:
            print(result)
    elif args.command == "render":
        variables = {}
        for item in args.var:
            if "=" not in item:
                raise SystemExit(f"Invalid --var: {item}. Use name=value.")
            key, value = item.split("=", 1)
            variables[key] = value
        print(render_prompt(Path(args.path), variables))

if __name__ == "__main__":
    main()
