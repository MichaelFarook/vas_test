#!/bin/sh
set -eu

for file in README.md AGENTS.md CLAUDE.md .gitignore .env.example; do
    if [ ! -s "$file" ]; then
        echo "Missing or empty file: $file" >&2
        exit 1
    fi
done

if ! grep -Fxq '@AGENTS.md' CLAUDE.md; then
    echo "CLAUDE.md must include @AGENTS.md on its own line." >&2
    exit 1
fi

tracked_env=$(git ls-files -- ':(glob)**/.env' ':(glob)**/.env.*' ':(exclude,glob)**/.env.example')
if [ -n "$tracked_env" ]; then
    printf 'Unexpected tracked environment files:\n%s\n' "$tracked_env" >&2
    exit 1
fi

# Compare all tracked files with the empty tree, including on a first commit.
empty_tree=$(git hash-object -t tree /dev/null)
git diff --check "$empty_tree" --

# Add project-specific lint and test commands here.
echo "Repository checks passed."
