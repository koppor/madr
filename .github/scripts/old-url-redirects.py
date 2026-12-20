"""Redirects the URLs of the former Jekyll homepage to the version "latest".

The Jekyll homepage had URLs like /madr/tooling.html and /madr/decisions/0001-....html.
Zensical builds /madr/<version>/tooling/ instead. For each page of the version "latest",
this script writes a redirect page at the old URL on the branch gh-pages, then pushes.
Run it from the repository root after mike has pushed gh-pages.
"""

import os
import subprocess
import tempfile

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Redirecting</title>
  <link rel="canonical" href="{target}">
  <meta http-equiv="refresh" content="0; url={target}">
  <script>location.replace("{target}" + location.hash);</script>
</head>
<body><a href="{target}">{target}</a></body>
</html>
"""


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def main():
    git("fetch", "origin", "gh-pages")
    work = tempfile.mkdtemp()
    git("worktree", "add", "--detach", work, "origin/gh-pages")
    latest = os.path.join(work, "latest")
    if not os.path.isdir(latest):
        print("No version 'latest' yet, no redirects written.")
        return
    for root, _dirs, files in os.walk(latest):
        if "index.html" not in files:
            continue
        page = os.path.relpath(root, latest).replace(os.sep, "/")
        if page == ".":
            continue  # /madr/ itself: mike's index.html redirects to the default version
        # /madr/decisions/ was also a page: it became /madr/decisions/index.html
        old = os.path.join(work, page + ".html")
        old_dirs = [old]
        if page == "decisions":
            old_dirs.append(os.path.join(work, "decisions", "index.html"))
        for path in old_dirs:
            target = os.path.relpath(root, os.path.dirname(path)).replace(os.sep, "/") + "/"
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(TEMPLATE.format(target=target))
    git("add", "--all", cwd=work)
    if not git("status", "--porcelain", cwd=work).strip():
        print("Redirects unchanged.")
        return
    git("commit", "-m", "Redirect URLs of the former Jekyll homepage to latest", cwd=work)
    git("push", "origin", "HEAD:gh-pages", cwd=work)
    print("Redirects pushed.")


if __name__ == "__main__":
    main()
