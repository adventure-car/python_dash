"""Makes python_dash.html: the whole web version in ONE file.

It holds only the small loader (web/main.py); the page downloads Python and pygame from
pygbag's CDN and the newest python_dash.py from GitHub every time it opens, so the file
never needs updating when the game changes.  Open it in a browser, or host it anywhere.

    python3 -m pygbag --build --app_name python-dash --title "Python Dash" web
    python3 web/make_single_html.py
"""
import base64
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
built = open(os.path.join(HERE, "build", "web", "index.html"), encoding="utf-8").read()
loader = open(os.path.join(HERE, "main.py"), "rb").read()
code = base64.b64encode(loader).decode("ascii")

start = built.index("    # unpack filesystem from compressed archive into work dir")
end = built.index("    # preloader will change to work dir")
unpack = ('    # (single-file page: the loader is inside this file, nothing to unpack)\n'
          '    import base64\n'
          '    (appdir / "assets").mkdir(parents=True, exist_ok=True)\n'
          '    (appdir / "assets" / "main.py").write_bytes(base64.b64decode(\n'
          '        "%s"))\n\n' % code)
page = built[:start] + unpack + built[end:]
page = re.sub(r"Loading Python Dash from web\.apk", "Loading Python Dash", page)
out = os.path.join(HERE, "python_dash.html")
open(out, "w", encoding="utf-8").write(page)
print("wrote", out, "(%d KB)" % (len(page) // 1024))
