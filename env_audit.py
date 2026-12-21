"""Compare environment variable names without printing secret values."""

import argparse
import sys


def variable_names(path):
    names = {}
    with open(path, encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            name, separator, value = line.partition("=")
            name = name.strip()
            if separator and name:
                names[name] = value.strip()
    return names


def audit(template_path, env_path):
    template = variable_names(template_path)
    current = variable_names(env_path)
    missing = sorted(set(template) - set(current))
    unexpected = sorted(set(current) - set(template))
    empty = sorted(name for name in set(template) & set(current) if not current[name])
    return missing, unexpected, empty


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", default=".env.example")
    parser.add_argument("--env", default=".env")
    args = parser.parse_args()
    missing, unexpected, empty = audit(args.template, args.env)
    print("Missing: " + (", ".join(missing) if missing else "none"))
    print("Unexpected: " + (", ".join(unexpected) if unexpected else "none"))
    print("Empty: " + (", ".join(empty) if empty else "none"))
    sys.exit(1 if missing or empty else 0)


if __name__ == "__main__":
    main()
