# Python Dash in a web browser (built with pygbag - see web/README.md).
#
# Every time the page loads, this downloads the newest python_dash.py from the GitHub
# repo and runs it, so refreshing the page always gives the latest version of the game.
# If GitHub can't be reached it runs the copy that was bundled when the page was built.
#
# The game itself is the normal desktop python_dash.py; only a few things are swapped
# for browser versions here: web requests, background work (browsers have no threads),
# saving (kept in the browser's storage) and opening folders.

import asyncio
import base64
import json
import os
import sys
import time
import types
from collections import deque

import pygame

REPO = "adventure-car/python_dash"
BRANCH = "main"
# The account server for the web version.  A page on https:// can only reach an https://
# server (for example a Cloudflare Tunnel address like https://python-dash.net/server).
# Leave it "" to use the game's own SERVER_URL when that is https.  ?server=<address> in
# the page's address overrides it.
WEB_SERVER_URL = ""

BROWSER = sys.platform == "emscripten"
HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLED = os.path.join(HERE, "python_dash.py")
STORE_PREFIX = "pydash:"            # localStorage keys for saved files
NOT_SAVED = ("music", "repo_skins", "repo_main_levels", "events.json")   # re-downloaded
BIGGEST_SAVED = 600 * 1024
MAX_STEPS = 4                       # most game updates for one drawing (see main)

if BROWSER:
    import platform as _plat               # pygbag's browser bridge
    window = _plat.window
    window.eval(r"""
window.pdXhr = function (method, url, b64, headersJson) {
  var x = new XMLHttpRequest();
  try {
    x.open(method, url, false);
    x.overrideMimeType('text/plain; charset=x-user-defined');
    var h = JSON.parse(headersJson || '{}');
    for (var k in h) { try { x.setRequestHeader(k, h[k]); } catch (e) {} }
    var body = null;
    if (b64) {
      var s = atob(b64), a = new Uint8Array(s.length);
      for (var i = 0; i < s.length; i++) a[i] = s.charCodeAt(i);
      body = a;
    }
    x.send(body);
    var t = x.responseText || '', parts = [];
    for (var i = 0; i < t.length; i += 32768) {
      var sub = t.substring(i, i + 32768), arr = new Array(sub.length);
      for (var j = 0; j < sub.length; j++) arr[j] = String.fromCharCode(sub.charCodeAt(j) & 255);
      parts.push(arr.join(''));
    }
    return x.status + ' ' + btoa(parts.join(''));
  } catch (e) { return '0 '; }
};
window.pdGet = function (k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } };
window.pdSet = function (k, v) { try { localStorage.setItem(k, v); return 1; } catch (e) { return 0; } };
window.pdDel = function (k) { try { localStorage.removeItem(k); } catch (e) {} };
window.pdKeys = function (p) {
  var out = [];
  try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i);
        if (k.indexOf(p) === 0) out.push(k); } } catch (e) {}
  return JSON.stringify(out);
};
window.pdParam = function (n) { try { return new URLSearchParams(location.search).get(n) || ''; }
                                catch (e) { return ''; } };
window.pdHttps = function () { return location.protocol === 'https:' ? 1 : 0; };
// The phone's on-screen keyboard: a hidden text box is focused while the game wants
// typing (and on any tap then - phones only open their keyboard from a tap).  Letters
// from a real keyboard reach the game directly; the ones only an on-screen keyboard
// sends (Android's) are queued here for the game to collect each frame.
(function () {
  var box = document.createElement('input');
  box.id = 'pdTyping';
  box.type = 'text';
  box.setAttribute('autocomplete', 'off');
  box.setAttribute('autocorrect', 'off');
  box.setAttribute('autocapitalize', 'off');
  box.setAttribute('spellcheck', 'false');
  box.style.cssText = 'position:fixed;left:0;bottom:0;width:1px;height:1px;opacity:0;' +
                      'font-size:16px;border:0;padding:0;z-index:-1';
  box.value = ' ';
  document.body.appendChild(box);
  window.pdTyped = '';
  window.pdWantText = 0;
  var realKey = false;
  box.addEventListener('keydown', function (e) {
    realKey = e.keyCode !== 229 && e.key !== 'Unidentified';
  });
  box.addEventListener('input', function (e) {
    if (!realKey) {
      if (e.inputType === 'deleteContentBackward') window.pdTyped += '\b';
      else if (e.inputType === 'insertLineBreak') window.pdTyped += '\n';
      else if (e.data) window.pdTyped += e.data;
      else if (box.value.length > 1) window.pdTyped += box.value.slice(1);
    }
    realKey = false;
    box.value = ' ';
  });
  function tapped() { if (window.pdWantText) { box.focus(); } }
  document.addEventListener('touchend', tapped, true);
  document.addEventListener('mouseup', tapped, true);
  window.pdTextMode = function (on) {
    window.pdWantText = on ? 1 : 0;
    try { if (on) { box.value = ' '; box.focus(); } else { box.blur(); } } catch (e) {}
  };
  window.pdTakeTyped = function () { var t = window.pdTyped; window.pdTyped = ''; return t; };
})();
// Fit the game to the screen: as big as it can be while keeping its shape, centred,
// black around it, no scrolling.  Re-done when the window turns or resizes (or a
// phone's keyboard opens).
(function () {
  var st = document.createElement('style');
  st.textContent = 'html,body{margin:0!important;padding:0!important;overflow:hidden!important;' +
    'width:100%;height:100%;background:#000!important;touch-action:none}' +
    '#canvas{position:fixed!important;margin:0!important}' +
    '#pdTurn{position:fixed;left:0;right:0;bottom:8px;text-align:center;color:#9aa;' +
    'font:15px sans-serif;pointer-events:none;z-index:10;display:none}';
  document.head.appendChild(st);
  var turn = document.createElement('div');
  turn.id = 'pdTurn';
  turn.textContent = 'Turn your phone sideways for a bigger game';
  document.body.appendChild(turn);
  function fit() {
    var c = document.getElementById('canvas');
    if (!c) return;
    var vv = window.visualViewport;
    var w = vv ? vv.width : window.innerWidth, h = vv ? vv.height : window.innerHeight;
    var k = Math.min(w / 960, h / 540);
    var cw = Math.floor(960 * k), ch = Math.floor(540 * k);
    c.style.width = cw + 'px';
    c.style.height = ch + 'px';
    c.style.left = Math.floor((w - cw) / 2) + 'px';
    c.style.top = Math.floor((h - ch) / 2) + 'px';
    c.style.right = 'auto';
    c.style.bottom = 'auto';
    turn.style.display = (navigator.maxTouchPoints > 0 && h > w) ? 'block' : 'none';
  }
  window.pdFit = fit;
  window.addEventListener('resize', fit);
  if (window.visualViewport) window.visualViewport.addEventListener('resize', fit);
  window.addEventListener('orientationchange', function () { setTimeout(fit, 300); });
  setInterval(fit, 500);          // (the page's own resizing can run after ours)
  fit();
})();
window.pdTouch = function () {
  try { return (navigator.maxTouchPoints > 0 && matchMedia('(pointer: coarse)').matches) ? 1 : 0; }
  catch (e) { return 0; } };
""")


# ---- web requests -------------------------------------------------------------------
FORBIDDEN = {"user-agent", "content-length", "host", "connection"}


def browser_request(method, url, data=None, headers=None, timeout=15):
    """The game's net_request, done with the browser's XMLHttpRequest."""
    h = {k: v for k, v in (headers or {}).items() if k.lower() not in FORBIDDEN}
    reply = str(window.pdXhr(method, url, base64.b64encode(data).decode("ascii")
                             if data else "", json.dumps(h)))
    status, _, body = reply.partition(" ")
    status = int(status or 0)
    if status == 0:
        raise OSError("Couldn't connect to " + url)
    return status, base64.b64decode(body) if body else b""


def fetch_text(url):
    if BROWSER:
        status, body = browser_request("GET", url)
    else:
        import urllib.request
        with urllib.request.urlopen(url, timeout=15) as r:
            status, body = r.status, r.read()
    if status != 200:
        raise OSError("HTTP %d" % status)
    return body.decode("utf-8")


# ---- background work: browsers have no threads, so it runs between frames ------------
_jobs = deque()


def run_later(target, *args):
    _jobs.append((target, args))


def run_one_job():
    if _jobs:
        target, args = _jobs.popleft()
        try:
            target(*args)
        except Exception as ex:
            print("background job failed:", ex)


# ---- the on-screen keyboard ----------------------------------------------------------
SPECIAL_KEYS = {"\b": pygame.K_BACKSPACE, "\n": pygame.K_RETURN}


def wants_text(game):
    """Is the game waiting for typing (a name, a password, a search...)?"""
    if hasattr(game, "text_entry_active"):
        return bool(game.text_entry_active())
    return game.state in ("account", "olform", "mainsetup")      # (older game files)


class Keyboard:
    def __init__(self):
        self.on = False

    def check(self, game):
        want = wants_text(game)
        if want != self.on:
            self.on = want
            window.pdTextMode(1 if want else 0)
        for ch in str(window.pdTakeTyped()):
            key = SPECIAL_KEYS.get(ch, ord(ch.lower()) if ch.isascii() else 0)
            text = "" if ch in SPECIAL_KEYS else ch
            for kind in (pygame.KEYDOWN, pygame.KEYUP):
                pygame.event.post(pygame.event.Event(kind, key=key, unicode=text, mod=0,
                                                     scancode=0, virtual=True))


# ---- saves: the game's data folder is copied to the browser's storage ----------------
def saved_files(data_dir):
    out = {}
    for root, dirs, files in os.walk(data_dir):
        rel_root = os.path.relpath(root, data_dir)
        if rel_root.split(os.sep)[0] in NOT_SAVED:
            continue
        for fn in files:
            rel = os.path.normpath(os.path.join(rel_root, fn))
            if rel in NOT_SAVED:
                continue
            p = os.path.join(root, fn)
            try:
                st = os.stat(p)
            except OSError:
                continue
            if st.st_size <= BIGGEST_SAVED:
                out[rel] = (st.st_mtime, st.st_size)
    return out


def restore_files(data_dir):
    for key in json.loads(str(window.pdKeys(STORE_PREFIX))):
        rel = key[len(STORE_PREFIX):]
        if ".." in rel.split("/"):
            continue
        p = os.path.join(data_dir, rel)
        try:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "wb") as f:
                f.write(base64.b64decode(str(window.pdGet(key))))
        except Exception as ex:
            print("couldn't restore", rel, ex)


class Saver:
    """Copies changed save files into localStorage (and drops deleted ones)."""

    def __init__(self, data_dir):
        self.dir = data_dir
        self.seen = saved_files(data_dir)

    def check(self):
        now = saved_files(self.dir)
        for rel, stamp in now.items():
            if self.seen.get(rel) != stamp:
                try:
                    with open(os.path.join(self.dir, rel), "rb") as f:
                        raw = f.read()
                    if not window.pdSet(STORE_PREFIX + rel.replace(os.sep, "/"),
                                        base64.b64encode(raw).decode("ascii")):
                        print("browser storage is full - couldn't save", rel)
                except OSError:
                    pass
        for rel in set(self.seen) - set(now):
            window.pdDel(STORE_PREFIX + rel.replace(os.sep, "/"))
        self.seen = now


# ---- load the game -------------------------------------------------------------------
def page_branch():
    """?branch=<name> in the page's address runs that branch (to try an update first)."""
    if BROWSER:
        b = str(window.pdParam("branch")).strip()
        if b and all(c.isalnum() or c in "-_./" for c in b):
            return b
    return BRANCH


def load_game_source():
    """The newest python_dash.py from GitHub, or the bundled copy."""
    url = "https://raw.githubusercontent.com/%s/%s/python_dash.py?t=%d" % (
        REPO, page_branch(), int(time.time()))
    try:
        src = fetch_text(url)
        compile(src, "python_dash.py", "exec")          # (only use it if it's valid)
        print("Python Dash: running the newest version from GitHub")
        return src
    except Exception as ex:
        print("Python Dash: GitHub unavailable (%s) - using the bundled copy" % ex)
        if not os.path.exists(BUNDLED):         # (the single-file page has none)
            raise RuntimeError("Couldn't download the game from GitHub - check the "
                               "internet connection and refresh the page")
        with open(BUNDLED, encoding="utf-8") as f:
            return f.read()


def load_game():
    src = load_game_source()
    path = os.path.join(HERE, "python_dash_live.py")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(src)
    except OSError:
        path = BUNDLED
    mod = types.ModuleType("python_dash")
    mod.__file__ = path
    sys.modules["python_dash"] = mod
    exec(compile(src, path, "exec"), mod.__dict__)
    return mod


def adapt_for_browser(pd):
    pd.net_request = browser_request
    pd.TOUCH_SCREEN = bool(window.pdTouch())   # a phone / tablet: touch buttons
    if page_branch() != BRANCH and hasattr(pd, "REPO_BRANCH"):
        pd.REPO_BRANCH = page_branch()      # its levels, skins and events too
    pd.run_bg = run_later

    sync = pd._sync                     # progress sync: no thread, send between frames
    sync.start = lambda token: setattr(sync, "token", token)
    push = sync.push

    def push_later(data):
        push(data)
        if sync.token:
            run_later(sync.send_once)
    sync.push = push_later

    server = str(window.pdParam("server")).strip().rstrip("/") or WEB_SERVER_URL
    urls = [server] if server else list(pd.SERVER_URLS)
    if window.pdHttps():                # an https page can't reach http:// servers
        urls = [u for u in urls if u.startswith("https://")]
    pd.SERVER_URLS = urls
    pd.SERVER_ON = bool(urls)

    make_display = pd.make_display

    def web_display(fullscreen):
        # the page keeps its one canvas: making a new (fullscreen) one turns it black.
        # The browser's own fullscreen (F11, or the page's button) works instead.
        # A plain 960x540 window (no SCALED): the page stretches it to fit the screen.
        # (SCALED would draw it at whole-number sizes only, with black borders.)
        return pygame.display.get_surface() or pygame.display.set_mode((pd.W, pd.H))
    pd.make_display = web_display

    game_cls = pd.Game
    game_cls.quit = lambda self: self.go_home()

    def no_folder(self, path):
        self.say("Folders can't be opened in the browser version")
        return False
    game_cls.open_folder = no_folder


async def main():
    if BROWSER:
        restore_files(os.path.join(os.path.expanduser("~"), ".python_dash"))
    pd = load_game()
    if BROWSER:
        adapt_for_browser(pd)
    game = pd.Game()
    saver = Saver(pd.DATA_DIR) if BROWSER else None
    keyboard = Keyboard() if BROWSER else None
    last_save_check = last_sync = time.time()
    # The game moves one step per update at 60 updates a second.  A browser that draws
    # less often (a slower computer, or a battery saver that limits pages to 30 fps)
    # gets more than one update per drawing, so the game always runs at the right speed.
    step = 1.0 / pd.FPS
    behind, last = 0.0, time.perf_counter()
    perf = BROWSER and str(window.pdParam("perf")) == "1"     # ?perf=1: timings
    p_draws = p_updates = 0
    p_time, p_last = 0.0, time.perf_counter()
    while True:
        now = time.perf_counter()
        behind = min(behind + now - last, MAX_STEPS * step)
        last = now
        if behind < step * 0.8:             # (a screen faster than 60 Hz: wait a little)
            await asyncio.sleep(0)
            continue
        if keyboard:
            keyboard.check(game)
        for e in pygame.event.get():
            game.handle_event(e)
        steps = 0
        while behind >= step * 0.8 and steps < MAX_STEPS:
            game.update()
            behind -= step
            steps += 1
        behind = max(behind, -step * 0.5)
        t_draw = time.perf_counter()
        game.draw()
        game.clock.tick()                   # (for the Show FPS setting)
        run_one_job()
        if perf:
            p_draws += 1
            p_updates += steps
            p_time += time.perf_counter() - t_draw
            if now - p_last > 3:
                secs = now - p_last
                window.console.log("PERF state=%s draws/s=%.0f updates/s=%.0f draw=%.1fms" % (
                    game.state, p_draws / secs, p_updates / secs,
                    1000 * p_time / max(1, p_draws)))
                p_draws = p_updates = 0
                p_time, p_last = 0.0, now
        wall = time.time()
        if saver and wall - last_save_check > 2:
            last_save_check = wall
            saver.check()
        if BROWSER and wall - last_sync > 30:
            last_sync = wall
            if pd._sync.pending is not None and pd._sync.token:
                run_later(pd._sync.send_once)
        await asyncio.sleep(0)


asyncio.run(main())
