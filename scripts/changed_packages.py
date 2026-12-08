import json
import os
import subprocess
import sys
from pathlib import Path

RUN_ALL = ("shared/", "scripts/", ".github/")


def affected(files, packages):
    if any(f.startswith(RUN_ALL) for f in files):
        return sorted(packages)
    touched = {f.split("/")[1] for f in files if f.startswith("packages/") and f.count("/") >= 2}
    return sorted(touched & set(packages))


def changed_files(base, head):
    if not base or set(base) == {"0"}:
        return ["shared/"]
    out = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...{head}"],
        capture_output=True, text=True, check=True,
    )
    return out.stdout.split()


def main():
    base, head = sys.argv[1], sys.argv[2]
    packages = [p.name for p in Path("packages").iterdir() if p.is_dir()]
    result = json.dumps(affected(changed_files(base, head), packages))
    print(f"packages={result}")
    output = os.environ.get("GITHUB_OUTPUT") 
    if output:
        with open(output, "a") as f:
            f.write(f"packages={result}\n")


if __name__ == "__main__":
    main()
