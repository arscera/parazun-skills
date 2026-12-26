"""The sign-in of a host with no display.

The owner ruled that the skill opens a headed browser and the user signs in
inside that window, and that the profile stays in a fixed place so a later run
reuses the session. This module is the route for a host that has no display:
the user does not travel, and the profile does not travel.

    1. Start a virtual display and the headed browser on it.
    2. Serve a small bridge that shows the page of that browser, and print ONE link.
    3. The user opens the link in their own browser and signs in as usual.
    4. The user closes the view. The lane probes the session and reports.

The user does two things: open a link, and sign in.

**No install.** The route of the plan named a web bridge of x11vnc, noVNC and
websockify, which is a change to the host and needs root. This module needs
neither: it streams the frames of the page over the DevTools protocol, which
the browser already speaks, and it sends the clicks and the keys back the same
way. It shows the PAGE and not the whole desktop, so the exposure is narrower
than the desktop route.

**The four rules the route holds.**

- The sign-in and the reads use the SAME exit. The proxy and the locale come
  from the same environment the reads read, and the profile is the same
  directory, so the session is made on the exit it is read from.
- The link is reachable only from the Mirai network. The bridge binds the
  Mirai address of the host, refuses a public address, carries a one-time
  token, serves ONE client, and stops when the sign-in is done or the view is
  idle. No browser-control port is exposed to the internet.
- The receipt is a probe read, never the directory. A profile directory proves
  nothing: this host already holds one with no cookie database. The lane
  reports signed in only when a page read answers as a signed-in customer.
- A dead session is a state, not a failure. When the session expires the lane
  says "not signed in" and offers the link again.

**What never enters a log, a file or a transcript.** The password is typed by
the user into the page. The bridge writes no request log (the token travels in
the query string), no frame, no key and no cookie value. The receipt prints the
NAMES of the session cookies and never their values.
"""

from __future__ import annotations

import asyncio
import base64
import importlib
import ipaddress
import json
import os
import queue
import secrets
import shutil
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path

from .driver import BrowserError, profile_directory
from .provider import SESSION_COOKIE_NAMES, page_state

DEFAULT_PORT = 8791
DEFAULT_DISPLAY = ":97"
DEFAULT_NO_CLIENT_SECONDS = 1800
DEFAULT_IDLE_SECONDS = 1800
DEFAULT_TOTAL_SECONDS = 7200
VIEWPORT = {"width": 1280, "height": 800}
SCREEN = "1400x900x24"

CHROME_CANDIDATES = ("/usr/bin/google-chrome", "/usr/bin/google-chrome-stable",
                     "/usr/bin/chromium", "/usr/bin/chromium-browser",
                     "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                     "/Applications/Chromium.app/Contents/MacOS/Chromium")

PAGE_HTML = """<!doctype html>
<html><head><meta charset="utf-8"><title>Sign in</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
 body{margin:0;background:#111;color:#eee;font:14px/1.4 system-ui,sans-serif}
 #bar{display:flex;gap:8px;align-items:center;padding:6px 10px;background:#1c1c1c}
 #url{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#9aa}
 #done{padding:6px 14px;border:0;border-radius:4px;background:#2d7;color:#012;font-weight:600;cursor:pointer}
 #nav{flex:0 0 320px;padding:5px 8px;border:1px solid #444;border-radius:4px;background:#111;color:#eee}
 #go{padding:6px 10px;border:0;border-radius:4px;background:#37c;color:#fff;cursor:pointer}
 #stage{display:block;margin:0 auto;max-width:100%;cursor:default}
 #note{padding:6px 10px;color:#889;font-size:12px}
</style></head>
<body>
<div id="bar"><span id="url">connecting...</span>
<input id="nav" placeholder="go to an address, e.g. amazon.com/ap/signin">
<button id="go">Go</button><button id="done">Done</button></div>
<img id="stage" alt="the browser window">
<div id="note">This is the browser on the host. Type and click here; the host browser
receives them. Nothing you type is written to a log. Press Done when you are signed in.</div>
<script>
const img = document.getElementById('stage');
const urlBox = document.getElementById('url');
const token = new URLSearchParams(location.search).get('t') || '';
const ws = new WebSocket((location.protocol === 'https:' ? 'wss://' : 'ws://')
                         + location.host + '/ws?t=' + encodeURIComponent(token));
ws.onmessage = (ev) => {
  const m = JSON.parse(ev.data);
  if (m.t === 'f') { img.src = 'data:image/jpeg;base64,' + m.d; }
  else if (m.t === 'u') { urlBox.textContent = m.v; }
  else if (m.t === 'x') { urlBox.textContent = m.v; ws.close(); }
};
const frac = (ev) => {
  const r = img.getBoundingClientRect();
  return {x: (ev.clientX - r.left) / r.width, y: (ev.clientY - r.top) / r.height};
};
const send = (o) => { if (ws.readyState === 1) ws.send(JSON.stringify(o)); };
img.addEventListener('mousedown', (ev) => { send({t:'m', k:'down', ...frac(ev), button:'left'}); ev.preventDefault(); });
img.addEventListener('mouseup',   (ev) => { send({t:'m', k:'up',   ...frac(ev), button:'left'}); ev.preventDefault(); });
let lastMove = 0;
img.addEventListener('mousemove', (ev) => {
  const now = Date.now();
  if (now - lastMove < 40) return;
  lastMove = now;
  send({t:'m', k:'move', ...frac(ev)});
});
const VK = {Enter:13, Backspace:8, Tab:9, Escape:27, ArrowLeft:37, ArrowUp:38,
            ArrowRight:39, ArrowDown:40, Delete:46, Home:36, End:35, PageUp:33, PageDown:34};
const TEXT_OF = {Enter:'\\r', Tab:'\\t'};
document.addEventListener('keydown', (ev) => {
  if (ev.ctrlKey || ev.metaKey || ev.altKey) return;
  if (ev.key.length === 1) { send({t:'text', v:ev.key}); ev.preventDefault(); return; }
  if (ev.key in VK) {
    const base = {t:'k', key:ev.key, code:ev.code, vk:VK[ev.key]};
    send({...base, k:'down', text: TEXT_OF[ev.key] || ''});
    send({...base, k:'up'});
    ev.preventDefault();
  }
});
document.addEventListener('paste', (ev) => {
  const text = (ev.clipboardData || window.clipboardData).getData('text');
  if (text) { send({t:'text', v:text}); ev.preventDefault(); }
});
document.getElementById('done').addEventListener('click', () => send({t:'done'}));
const navBox = document.getElementById('nav');
const goNow = () => {
  const v = navBox.value.trim();
  if (v) { send({t:'nav', v:v}); navBox.value = ''; navBox.blur(); }
};
document.getElementById('go').addEventListener('click', goNow);
navBox.addEventListener('keydown', (ev) => {
  ev.stopPropagation();
  if (ev.key === 'Enter') { goNow(); ev.preventDefault(); }
});
</script>
</body></html>
"""


# -- the host ---------------------------------------------------------------


def display_available() -> bool:
    """True when this host has a display a window can open on.

    A host with its own window server (macOS, Windows) never sets DISPLAY or
    WAYLAND_DISPLAY, so the two variables alone would call a machine with a
    screen headless and send it down the bridge route. The override
    PARAZUN_BROWSER_REMOTE still forces the bridge on such a host, and =0
    still forces the direct window.
    """
    if sys.platform in ("darwin", "win32"):
        return True
    return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


def chrome_path() -> str:
    """The browser binary of this host."""
    override = os.environ.get("PARAZUN_BROWSER_EXECUTABLE", "").strip()
    if override:
        return override
    for candidate in CHROME_CANDIDATES:
        if os.path.exists(candidate):
            return candidate
    raise BrowserError("No Chrome or Chromium binary was found on this host.")


def default_bind_host() -> str:
    """The address the bridge binds.

    The Mirai address of the host when there is one, so the link is reachable
    from the Mirai network and from nowhere else. Loopback when the host
    carries no WireGuard address: then the user reaches it with an SSH tunnel.
    An address is never hard-coded here, because an address rots.
    """
    override = os.environ.get("PARAZUN_BRIDGE_BIND", "").strip()
    if override:
        return override
    try:
        result = subprocess.run(["ip", "-o", "-4", "addr", "show"],
                                capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return "127.0.0.1"
    for line in (result.stdout or "").splitlines():
        parts = line.split()
        if len(parts) >= 4 and "wg" in parts[1]:
            return parts[3].split("/")[0]
    return "127.0.0.1"


def _is_private(address: str) -> bool:
    try:
        info = ipaddress.ip_address(address)
    except ValueError:
        return False
    return info.is_loopback or info.is_private or info.is_link_local


def check_bind_host(host: str) -> str:
    """The address to bind, after the public-address refusal."""
    resolved = host
    try:
        resolved = socket.gethostbyname(host)
    except OSError:
        pass
    if not _is_private(resolved):
        raise BrowserError(
            "The bridge refuses to bind %s: a browser-control port is never "
            "exposed to a public address. Bind the Mirai address or loopback."
            % host)
    return host


def _process_command(pid: str) -> str:
    """The command line of a live process, or "" when the process is gone.

    Linux answers from /proc. A host without /proc (macOS, the BSDs) answers
    from ps. A process that is alive and whose command line cannot be read
    answers with a blank, so the caller still treats it as alive.
    """
    if os.path.isdir("/proc/%s" % pid):
        try:
            with open("/proc/%s/cmdline" % pid, "rb") as handle:
                return handle.read().replace(b"\x00", b" ").decode("utf-8", "replace") or " "
        except OSError:
            return " "
    try:
        result = subprocess.run(["ps", "-o", "command=", "-p", pid],
                                capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return ""
    if result.returncode != 0:
        return ""
    return (result.stdout or "").strip() or " "


def clear_stale_lock(profile: str) -> str:
    """Clear the profile lock when, and only when, its holder is proven gone.

    A lock whose holder is alive is another browser's, and this lane never
    takes it. A lock whose holder is gone is stale, and Chrome refuses the next
    open on it.
    """
    lock = os.path.join(profile, "SingletonLock")
    if not os.path.islink(lock):
        return "no lock" if not os.path.exists(lock) else "the lock is not a symlink, left alone"
    target = os.readlink(lock)
    pid = target.rsplit("-", 1)[-1]
    if pid.isdigit():
        cmdline = _process_command(pid)
        if cmdline:
            if profile in cmdline:
                raise BrowserError(
                    "The profile %s is open in a live browser (pid %s). Close that "
                    "browser first." % (profile, pid))
            raise BrowserError(
                "The profile %s carries a lock whose holder (pid %s) is alive and is "
                "not this profile. This lane never takes another process's lock."
                % (profile, pid))
    for name in ("SingletonLock", "SingletonCookie", "SingletonSocket"):
        path = os.path.join(profile, name)
        try:
            os.unlink(path)
        except OSError:
            pass
    return "stale lock cleared (holder %s is gone)" % target


def start_virtual_display(number: str = DEFAULT_DISPLAY):
    """Start the virtual display, or report the display this host already has.

    A host with its own window server needs no virtual display and carries no
    Xvfb, so the function answers (None, None) and the caller sets no DISPLAY.
    """
    if sys.platform in ("darwin", "win32"):
        return None, None
    existing = os.environ.get("DISPLAY", "").strip()
    if existing:
        return None, os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")
    socket_path = "/tmp/.X11-unix/X%s" % number.lstrip(":")
    if os.path.exists(socket_path):
        return None, number
    process = subprocess.Popen(
        ["Xvfb", number, "-screen", "0", SCREEN, "-nolisten", "tcp"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    deadline = time.time() + 15
    while time.time() < deadline:
        if process.poll() is not None:
            raise BrowserError("The virtual display could not start on %s." % number)
        if os.path.exists(socket_path):
            return process, number
        time.sleep(0.2)
    process.terminate()
    raise BrowserError("The virtual display did not answer on %s." % number)


def stop_process(process) -> None:
    if process is None:
        return
    process.terminate()
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=10)


# -- the bridge -------------------------------------------------------------


class Bridge:
    """One link, one client, one browser window."""

    def __init__(self, host: str, port: int, token: str):
        self.host = host
        self.port = port
        self.token = token
        self.ready = threading.Event()
        self.stop = threading.Event()
        self.done = threading.Event()
        self.input: "queue.Queue[dict]" = queue.Queue()
        self.loop: asyncio.AbstractEventLoop | None = None
        self.thread: threading.Thread | None = None
        self.clients: set = set()
        self.connections = 0
        self.last_frame = ""
        self.frames_sent = 0
        self.connected_at: float | None = None
        self.last_input = time.time()

    # -- the server, in its own thread ---------------------------------

    def start(self) -> None:
        self.thread = threading.Thread(target=self._run, name="parazun-bridge", daemon=True)
        self.thread.start()
        error = getattr(self, "error", None)
        if error:
            raise BrowserError(error)
        if not self.ready.wait(timeout=20):
            raise BrowserError("The bridge did not start on %s:%d." % (self.host, self.port))

    def _run(self) -> None:
        asyncio.run(self._serve())

    async def _serve(self) -> None:
        from aiohttp import web

        app = web.Application()
        app.router.add_get("/", self._handle_page)
        app.router.add_get("/ws", self._handle_ws)
        runner = web.AppRunner(app, access_log=None)  # no request log: the token is in the query
        await runner.setup()
        site = web.TCPSite(runner, self.host, self.port)
        try:
            await site.start()
        except OSError as error:
            self.error = "The bridge could not bind %s:%d (%s)." % (self.host, self.port, error)
            self.ready.set()
            return
        self.loop = asyncio.get_running_loop()
        self.ready.set()
        while not self.stop.is_set():
            await asyncio.sleep(0.2)
        await runner.cleanup()

    async def _handle_page(self, request):
        from aiohttp import web

        token = request.query.get("t", "")
        if not secrets.compare_digest(token, self.token):
            raise web.HTTPNotFound()
        return web.Response(text=PAGE_HTML, content_type="text/html",
                            headers={"Cache-Control": "no-store"})

    async def _handle_ws(self, request):
        from aiohttp import web

        token = request.query.get("t", "")
        if not secrets.compare_digest(token, self.token):
            raise web.HTTPNotFound()
        if self.clients:
            raise web.HTTPConflict()
            raise web.HTTPNotFound()
        self.connections += 1
        socket = web.WebSocketResponse(max_msg_size=0)
        await socket.prepare(request)
        self.clients.add(socket)
        if self.last_frame:
            # a client that connects late still sees the window it came for
            await socket.send_str(json.dumps({"t": "f", "d": self.last_frame}))
        self.connected_at = time.time()
        self.last_input = time.time()
        try:
            async for message in socket:
                if message.type.name != "TEXT":
                    continue
                try:
                    payload = json.loads(message.data)
                except ValueError:
                    continue
                if isinstance(payload, dict):
                    self.last_input = time.time()
                    self.input.put(payload)
                    if payload.get("t") == "done":
                        self.done.set()
        finally:
            self.clients.discard(socket)
        return socket

    # -- called from the browser thread --------------------------------

    def push_frame(self, data_b64: str) -> None:
        if self.loop is None or not self.clients:
            return
        self.frames_sent += 1
        self.loop.call_soon_threadsafe(self._broadcast, {"t": "f", "d": data_b64})

    def push_url(self, url: str) -> None:
        if self.loop is None or not self.clients:
            return
        self.loop.call_soon_threadsafe(self._broadcast, {"t": "u", "v": url})

    def _broadcast(self, payload: dict) -> None:
        import json as _json

        text = _json.dumps(payload)
        for socket in list(self.clients):
            try:
                asyncio.create_task(socket.send_str(text))
            except Exception:  # noqa: BLE001 - a dead client must not stop the bridge
                self.clients.discard(socket)

    def close(self, reason: str = "") -> None:
        if self.loop is not None and self.clients:
            self.loop.call_soon_threadsafe(self._broadcast, {"t": "x", "v": reason or "closed"})
        self.stop.set()
        if self.thread is not None:
            self.thread.join(timeout=10)


# -- the input --------------------------------------------------------------


def dispatch_input(cdp, payload: dict, width: int, height: int) -> None:
    """Send one client event to the page."""
    kind = payload.get("t")
    if kind == "m":
        x = max(0.0, min(1.0, float(payload.get("x", 0.0)))) * width
        y = max(0.0, min(1.0, float(payload.get("y", 0.0)))) * height
        action = payload.get("k")
        types = {"down": "mousePressed", "up": "mouseReleased", "move": "mouseMoved"}
        if action not in types:
            return
        params = {"type": types[action], "x": x, "y": y}
        if action == "move":
            params["button"] = "none"
            params["buttons"] = 0
        else:
            params["button"] = payload.get("button", "left")
            params["clickCount"] = int(payload.get("clickCount", 1))
            # the bitmask of the buttons held at that moment: a press reported
            # with no button held does not synthesize a click
            params["buttons"] = 1 if action == "down" else 0
        cdp.send("Input.dispatchMouseEvent", params)
    elif kind == "k":
        action = payload.get("k")
        if action not in ("down", "up"):
            return
        params = {"type": "keyDown" if action == "down" else "keyUp",
                  "key": payload.get("key", ""), "code": payload.get("code", "")}
        if payload.get("vk"):
            params["windowsVirtualKeyCode"] = int(payload["vk"])
        if action == "down" and payload.get("text"):
            params["text"] = payload["text"]
        cdp.send("Input.dispatchKeyEvent", params)
    elif kind == "text":
        text = payload.get("v", "")
        if text:
            cdp.send("Input.insertText", {"text": text})


# -- the probe --------------------------------------------------------------


def probe_session(context, page, domain: str) -> dict:
    """The receipt: a page read, never the directory.

    The page is the fact. The cookie names are a corroboration and never the
    verdict, and no cookie value is ever printed.
    """
    address = ""
    body = ""
    try:
        page.goto("https://www.%s/" % domain, wait_until="domcontentloaded", timeout=60000)
        address = page.url or ""
        body = page.inner_text("body")[:20000]
        password_fields = page.locator("input[type=password]").count()
    except Exception as error:  # noqa: BLE001 - a probe reports its state
        return {"verdict": "unreadable", "signed_in": None,
                "reason": "the probe read failed: %s" % error, "address": address}

    state = page_state(address, body)
    names = []
    try:
        for cookie in context.cookies() or []:
            name = str(cookie.get("name") or "")
            if any(name.startswith(candidate) for candidate in SESSION_COOKIE_NAMES):
                names.append(name)
    except Exception:  # noqa: BLE001
        names = []

    account = ""
    try:
        node = page.locator("#nav-link-accountList-nav-line-1")
        if node.count():
            account = (node.first.inner_text() or "").strip()[:40]
    except Exception:  # noqa: BLE001
        account = ""

    if state["challenge"]:
        return {"verdict": "a bot check", "signed_in": None, "address": address,
                "reason": "Amazon asked for a bot check, so the session is unknown. "
                          "This is a state and not a failure.",
                "session_cookie_names": sorted(set(names)), "account_line": account}
    if state["sign_in"] or password_fields:
        return {"verdict": "not signed in", "signed_in": False, "address": address,
                "reason": "the page answered with the sign-in page.",
                "session_cookie_names": sorted(set(names)), "account_line": account}
    # The ruling of 2026-12-24 (F-58): the signed-in branch needs evidence of a
    # session. The page markers alone are the default branch, so any page that
    # is not Amazon, or an Amazon page whose markers change, read as signed in.
    # The account line of the page decides when the page carries one (the F-52
    # rule: an account line that says "sign in" is a signed-out page), and the
    # session cookie names decide when the page carries no account line.
    if account:
        signed = "sign in" not in account.lower()
        reason = ("the page carries a signed-in account line." if signed
                  else "the account line of the page says sign in.")
    else:
        signed = bool(names)
        reason = ("the page carries a session cookie name." if signed
                  else "the page carries neither an account line nor a session "
                       "cookie name, so the session is not proven.")
    if not signed:
        return {"verdict": "not signed in", "signed_in": False, "address": address,
                "reason": reason,
                "session_cookie_names": sorted(set(names)), "account_line": account}
    return {"verdict": "signed in", "signed_in": True, "address": address,
            "reason": reason,
            "session_cookie_names": sorted(set(names)), "account_line": account}


# -- the route --------------------------------------------------------------


def run_signin(domain: str, *, url: str | None = None, port: int | None = None,
               bind: str | None = None, no_client_seconds: int = DEFAULT_NO_CLIENT_SECONDS,
               idle_seconds: int = DEFAULT_IDLE_SECONDS,
               total_seconds: int = DEFAULT_TOTAL_SECONDS,
               display: str = DEFAULT_DISPLAY, probe=None) -> dict:
    """Open the browser on the sign-in page, serve the link, probe, report."""
    from patchright.sync_api import sync_playwright

    profile = profile_directory()
    os.makedirs(profile, exist_ok=True)
    lock_note = clear_stale_lock(profile)
    host = check_bind_host(bind or default_bind_host())
    port = int(port or os.environ.get("PARAZUN_BRIDGE_PORT") or DEFAULT_PORT)
    token = secrets.token_urlsafe(24)
    # The marketplace home page, and not the sign-in deep link: the bridge shows
    # the page and no address bar, so the user cannot recover from a deep link
    # that Amazon redirects. The home page always loads and carries "Sign in".
    target = url or ("https://www.%s/" % domain)


    previous_display = os.environ.get("DISPLAY")
    xvfb, display_name = start_virtual_display(display)
    if display_name:
        os.environ["DISPLAY"] = display_name
    bridge = Bridge(host, port, token)
    result: dict = {"profile": profile, "lock": lock_note, "bind": host, "port": port,
                    "display": display_name, "stopped": "", "frames_sent": 0}
    playwright = None
    context = None
    try:
        playwright = sync_playwright().start()
        launch: dict = {
            "user_data_dir": profile,
            "headless": False,  # the window is what the user signs in through
            "executable_path": chrome_path(),
            "args": ["--no-sandbox", "--window-size=1400,900", "--window-position=0,0"],
            "viewport": VIEWPORT,
        }
        locale = os.environ.get("PARAZUN_BROWSER_LOCALE", "").strip()
        if locale:
            launch["locale"] = locale
        proxy = os.environ.get("PARAZUN_BROWSER_PROXY", "").strip()
        if proxy:
            launch["proxy"] = {"server": proxy}
        context = playwright.chromium.launch_persistent_context(**launch)
        page = context.pages[0] if context.pages else context.new_page()
        page.goto(target, wait_until="domcontentloaded", timeout=60000)

        cdp = context.new_cdp_session(page)
        try:
            # A bare virtual display has no window manager, so the window is not
            # focused and Chrome swallows the first click as window activation.
            # The user would lose the click that focuses the sign-in field.
            cdp.send("Page.bringToFront")
            cdp.send("Emulation.setFocusEmulationEnabled", {"enabled": True})
        except Exception:  # noqa: BLE001 - the focus hint is a courtesy
            pass
        state = {"width": VIEWPORT["width"], "height": VIEWPORT["height"]}

        def on_frame(payload):
            metadata = payload.get("metadata") or {}
            state["width"] = int(metadata.get("deviceWidth") or state["width"])
            state["height"] = int(metadata.get("deviceHeight") or state["height"])
            try:
                cdp.send("Page.screencastFrameAck", {"sessionId": payload.get("sessionId")})
            except Exception:  # noqa: BLE001
                pass
            bridge.last_frame = payload.get("data", "")
            bridge.push_frame(payload.get("data", ""))

        cdp.on("Page.screencastFrame", on_frame)
        bridge.start()
        cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 70,
                                          "maxWidth": VIEWPORT["width"],
                                          "maxHeight": VIEWPORT["height"],
                                          "everyNthFrame": 1})
        try:
            shot = cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": 70})
            if shot.get("data"):
                bridge.push_frame(shot["data"])
        except Exception:  # noqa: BLE001 - a first frame is a courtesy, never a requirement
            pass


        link = "http://%s:%d/?t=%s" % (host, port, token)
        print("Open this link in your own browser and sign in to Amazon:")
        print(link)
        print("The bridge serves one client and stops when you press Done, when the "
              "view is idle, or after %d minutes." % (total_seconds // 60))
        sys.stdout.flush()

        started = time.time()
        last_url = ""
        last_push = time.time()
        stopped = ""
        while True:
            page.wait_for_timeout(50)  # lets the browser deliver its frames
            while True:
                try:
                    payload = bridge.input.get_nowait()
                except queue.Empty:
                    break
                if payload.get("t") == "nav":
                    # the bridge shows the page and no address bar, so the user
                    # needs a way forward when the site lands somewhere without
                    # the entry they came for
                    wanted = str(payload.get("v") or "").strip()
                    if wanted:
                        if not wanted.startswith("http"):
                            wanted = "https://" + wanted
                        try:
                            page.goto(wanted, wait_until="domcontentloaded", timeout=60000)
                        except Exception:  # noqa: BLE001 - a bad address is the user's to fix
                            pass
                    continue
                dispatch_input(cdp, payload, state["width"], state["height"])
            current_url = page.url or ""
            if current_url != last_url:
                last_url = current_url
                bridge.push_url(current_url)
            if bridge.clients and time.time() - last_push > 2.0:
                # the screencast speaks only when the page changes, so a
                # heartbeat frame keeps a late or idle client looking at the
                # window it connected for
                last_push = time.time()
                try:
                    shot = cdp.send("Page.captureScreenshot", {"format": "jpeg", "quality": 70})
                    if shot.get("data"):
                        bridge.last_frame = shot["data"]
                        bridge.push_frame(shot["data"])
                except Exception:  # noqa: BLE001
                    pass
            now = time.time()
            if bridge.done.is_set():
                stopped = "the user pressed Done"
                break
            if bridge.connected_at is None and now - started > no_client_seconds:
                stopped = "nobody opened the link"
                break
            if bridge.connected_at is not None and now - bridge.last_input > idle_seconds:
                stopped = "the view was idle"
                break
            if now - started > total_seconds:
                stopped = "the time limit"
                break
        result["stopped"] = stopped
        result["frames_sent"] = bridge.frames_sent
        result["probe"] = (probe or probe_session)(context, page, domain)
    finally:
        try:
            bridge.close(result.get("stopped") or "closed")
        except Exception:  # noqa: BLE001
            pass
        try:
            if context is not None:
                context.close()
        except Exception:  # noqa: BLE001
            pass
        try:
            if playwright is not None:
                playwright.stop()
        except Exception:  # noqa: BLE001
            pass
        stop_process(xvfb)
        if previous_display is None:
            os.environ.pop("DISPLAY", None)
        else:
            os.environ["DISPLAY"] = previous_display
    return result


def report(result: dict) -> int:
    """Print the receipt of the route."""
    probe = result.get("probe") or {}
    print("Stopped on: %s" % (result.get("stopped") or "nothing"))
    print("Frames served: %d" % result.get("frames_sent", 0))
    print("Profile: %s" % result.get("profile"))
    print("Lock: %s" % result.get("lock"))
    shown = result.get("display")
    print("Bridge: %s:%s on %s" % (result.get("bind"), result.get("port"),
                                   ("display %s" % shown) if shown else "the display of this host"))
    print("Probe verdict: %s" % probe.get("verdict", "not run"))
    if probe.get("reason"):
        print("Reason: %s" % probe["reason"])
    if probe.get("address"):
        print("Page: %s" % probe["address"])
    if probe.get("account_line"):
        print("Account line: %s" % probe["account_line"])
    names = probe.get("session_cookie_names") or []
    print("Session cookie names: %s" % (", ".join(names) if names else "none"))
    return 0 if probe.get("signed_in") else 1



SIGNIN_PACKAGES = ("patchright", "aiohttp")
REEXEC_VARIABLE = "PARAZUN_SIGNIN_REEXEC"


def _signin_packages_present() -> bool:
    """True when this interpreter carries the packages the bridge needs."""
    for name in SIGNIN_PACKAGES:
        try:
            importlib.import_module(name)
        except ImportError:
            return False
    return True


def _reexec_under_uv(domain: str, label: str) -> int:
    """Run this route in an ephemeral uv environment that carries its packages.

    The collection installs nothing for the customer: the browser lane already
    runs through uv, and this route needs two packages the interpreter that
    runs the CLI may not carry. The child runs this module, so the link, the
    frames and the receipt are the child's own.
    """
    uv = shutil.which("uv")
    if not uv:
        raise BrowserError(
            "The sign-in route needs the Python packages %s and this interpreter "
            "does not carry them. Install uv and the route runs with no other "
            "step, or install them into the interpreter that runs the CLI."
            % " and ".join(SIGNIN_PACKAGES))
    root = str(Path(__file__).resolve().parents[3])
    environment = dict(os.environ)
    inherited = environment.get("PYTHONPATH", "")
    environment["PYTHONPATH"] = root + (os.pathsep + inherited if inherited else "")
    environment[REEXEC_VARIABLE] = "1"
    command = [uv, "run", "--no-project"]
    for name in SIGNIN_PACKAGES:
        command += ["--with", name]
    command += ["python", "-m", "tools.parazun.browser.remote_signin", domain, label]
    return subprocess.run(command, env=environment).returncode


def main(domain: str, label: str = "") -> int:
    """The `browser signin` command of a host with no display."""
    if not _signin_packages_present():
        if os.environ.get(REEXEC_VARIABLE):
            raise BrowserError(
                "The sign-in route ran under uv and still cannot import %s."
                % " and ".join(SIGNIN_PACKAGES))
        return _reexec_under_uv(domain, label)
    result = run_signin(domain)
    verdict = (result.get("probe") or {}).get("verdict", "not run")
    print("Amazon session of %s: %s" % (label or domain, verdict))
    return report(result)


if __name__ == "__main__":
    argv = sys.argv[1:]
    raise SystemExit(main(argv[0] if argv else "amazon.com",
                          argv[1] if len(argv) > 1 else ""))
