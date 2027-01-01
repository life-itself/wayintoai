#!/usr/bin/env python3
"""Write the share links under every pull quote in posts/.

Write `> [!pullquote]` then `> The quote.` and run this. It adds or refreshes the
share line, and stops if a quote is too long to fit in a post on X with the link.
"""
import glob
import re
import sys
from urllib.parse import quote

LIMIT = 255  # X allows 280; the link takes 23 and the space and quote marks a few more
BLOCK = re.compile(r"^> \[!pullquote\]\n> (.+)\n(?:>\n> Share: .*\n)?", re.M)
failed = False

for path in sorted(glob.glob("posts/*.md")):
    text = open(path).read()
    url = "https://wayintoai.com/" + path[:-3]

    def links(m):
        global failed
        words = m[1].strip()
        if len(words) > LIMIT:
            failed = True
            print(f"{path}: {len(words)} characters, limit {LIMIT}: {words[:50]}…")
            return m[0]
        t, u = quote(words, safe=""), quote(url, safe="")
        share = (
            f"[X](https://x.com/intent/post?text={t}&url={u}) · "
            f"[Bluesky](https://bsky.app/intent/compose?text={t}%20{u}) · "
            f"[LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url={u})"
        )
        return f"> [!pullquote]\n> {words}\n>\n> Share: {share}\n"

    new = BLOCK.sub(links, text)
    if new != text:
        open(path, "w").write(new)
        print("updated", path)

sys.exit(failed)
