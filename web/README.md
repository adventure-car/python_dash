# Python Dash in a web browser

This folder makes a version of the game that runs in a web page, so it works on any
computer with a modern browser (Windows, Mac, Linux, Chromebooks) without installing
Python.  It uses [pygbag](https://github.com/pygame-web/pygbag), which runs Python and
pygame-ce inside the browser.

## Always up to date

`main.py` is a small loader.  Every time the page loads it downloads the newest
`python_dash.py` from the repo's `main` branch and runs it, so **refreshing the page
gives the latest version** - no rebuild needed when the game changes.  If GitHub can't
be reached it runs the copy that was bundled when the page was built.

Add `?branch=<name>` to the page's address to try a branch before merging it, e.g.
`.../python_dash/?branch=v1.0.0-skins`.

## One file: python_dash.html

`web/python_dash.html` is the whole web version in a single file.  It only holds the
small loader, so it never needs updating: every time it opens it downloads Python and
pygame from pygbag's site and the newest `python_dash.py` from GitHub.  Open it straight
from your computer (double-click it), send it to someone, or put it on any website.  It
needs the internet each time it opens.

To make it again after changing `main.py`:

```
python3 -m pygbag --build --app_name python-dash --title "Python Dash" web
python3 web/make_single_html.py
```

## Putting it online (GitHub Pages, free)

1. On GitHub: **Settings -> Pages -> Build and deployment -> Source: GitHub Actions**.
2. The **Web version** workflow (`.github/workflows/web.yml`) builds and publishes it
   whenever `web/` or `python_dash.py` changes on `main` (or run it by hand from the
   Actions tab).
3. The game is then at `https://adventure-car.github.io/python_dash/`.

## What's different in the browser

- **Saves** are kept in the browser's storage (per browser and computer).  Clearing the
  site's data deletes them - sign in to keep progress on the server.
- **Accounts** need the server at an `https://` address (a page on https can't reach
  `http://`).  Set `WEB_SERVER_URL` in `main.py`, or add `?server=https://...` to the
  page's address.  The server already allows requests from the web page.
- **Screen size:** the game fills as much of the window as it can while keeping its
  shape, centred on black, and refits when the window or phone turns.  On a phone held
  upright it says to turn the phone sideways for a bigger game.
- **Phones:** while the game waits for typing (signing in, naming a level, searching)
  the phone's on-screen keyboard opens - tap the screen if it hasn't.  The pause menu
  gets a PRACTICE MODE button when there's no keyboard.
- **Open folder** buttons say they aren't available, and QUIT goes back to the home
  screen.
- The first click on the page starts it (browsers only allow sound after a click).

## Trying it on your computer

```
pip install pygbag
cp python_dash.py web/
python3 -m pygbag web
```

then open http://localhost:8000.
