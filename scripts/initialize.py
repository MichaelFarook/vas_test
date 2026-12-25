"""Fill project placeholders in Markdown files before setup is removed."""

import os
import re
import subprocess
from pathlib import Path

repository = os.environ["GITHUB_REPOSITORY"]
name = repository.split("/", 1)[1]
description = os.environ.get("PROJECT_DESCRIPTION", "").strip()
values = {
    "<project_name>": name,
    "<repository_url>": f"{os.environ['GITHUB_SERVER_URL']}/{repository}",
    "<project_description>": description or f"Source code and documentation for {name}.",
}
tokens = re.compile("|".join(map(re.escape, values)))

files = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md", ":!scripts/**"])
for filename in files.decode().split("\0")[:-1]:
    path = Path(filename)
    if path.resolve() != Path.cwd() / path:
        raise ValueError(f"Refusing to edit a symlink: {filename}")

    original = path.read_text(encoding="utf-8")
    updated = tokens.sub(lambda match: values[match[0]], original)
    if re.search(r"<[a-z]+_[a-z_]+>", updated):
        raise ValueError(f"Unresolved placeholder in {filename}")
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        print(f"Updated {filename}")
