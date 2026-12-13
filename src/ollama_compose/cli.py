import argparse
import json
import sys
from .core import load_stack, render_compose, validate_stack


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ollama-compose")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate")
    validate.add_argument("path")
    render = sub.add_parser("render")
    render.add_argument("path")
    render.add_argument("--output")
    args = parser.parse_args(argv)
    config = load_stack(args.path)
    findings = validate_stack(config)
    if args.command == "validate":
        print(json.dumps(findings, indent=2))
    else:
        if any(x["severity"] == "error" for x in findings):
            print(json.dumps(findings, indent=2))
            return 1
        text = render_compose(config)
        if args.output:
            open(args.output, "w", encoding="utf-8").write(text)
        else:
            print(text)
    return 1 if args.command == "validate" and any(x["severity"] == "error" for x in findings) else 0

if __name__ == "__main__":
    sys.exit(main())
