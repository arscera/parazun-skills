"""The browser that reads the review list page.

The browser is the customer's own. The binding is ``patchright-cli`` through
``uvx``, so the machine needs no install step. The profile directory holds the
Amazon session between the runs, and the named session stops two reads from
racing each other.

The collection holds no credential. The session is the customer's own, and the
customer signs in with their own password, on their own machine.

The command writes its error block to stdout, so a failure carries both
streams into the message.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent

DEFAULT_SESSION = "parazun-amazon"
DEFAULT_PROFILE = "~/.config/parazun/amazon-profile"
DEFAULT_TIMEOUT = 120


class BrowserError(RuntimeError):
    """The browser could not do what it was asked to do."""


def command_prefix() -> list[str]:
    """The command that runs the browser.

    The override lets a caller point at another binding, the same way the
    fleet points its AI Mode transport at another engine.
    """
    # The launcher is uvx ON PURPOSE: most users do not have patchright-cli
    # installed, and uvx installs it on the first read, so the customer runs
    # no install step. Measured 2026-12-20 on this host: uvx resolves and runs
    # the tool in 0.67 s and the browser opens a page headed and headless, so
    # the launcher does NOT fail. The PyPI read the L3 census recorded does
    # not come from here: it is `patchright_cli/cli.py:390 _PYPI_URL`, the
    # tool's own code.
    override = os.environ.get("PARAZUN_BROWSER_CMD", "").strip()
    if override:
        return override.split()
    if shutil.which("uvx"):
        return ["uvx", "patchright-cli"]
    if shutil.which("patchright-cli"):
        return ["patchright-cli"]
    raise BrowserError(
        "The browser of this collection is patchright-cli, run through uvx. "
        "Install uv (pip install uv, or brew install uv) and the read works "
        "with no other step.")


def browser_environment() -> dict:
    """The environment of one browser command.

    The tool checks PyPI for a newer release on `open`, at most once a day
    (`patchright_cli/cli.py`, `_warn_outdated_version`, `_PYPI_URL`). That
    request is a read no skill's Data Sources table names: the L3 census failed
    amazon-product-research on `GET /pypi/patchright-cli/json` on 2026-12-20.
    The tool's own switch turns the check off, so the launcher stays uvx and
    the customer still installs nothing. A caller that sets the variable
    itself keeps its value.
    """
    environment = dict(os.environ)
    environment.setdefault("PATCHRIGHT_CLI_NO_VERSION_CHECK", "1")
    return environment


def profile_directory() -> str:
    """The directory that holds the Amazon session of this machine."""
    value = os.environ.get("PARAZUN_BROWSER_PROFILE", "").strip()
    if value:
        return os.path.abspath(os.path.expanduser(value))
    return os.path.abspath(os.path.expanduser(DEFAULT_PROFILE))


def headless_default() -> bool:
    """True when the browser runs without a window.

    The window is what a customer signs in through, so the default is a
    window. A machine with no display needs the other default, and the
    customer signs in once on a machine with a display and copies the
    profile over.
    """
    value = os.environ.get("PARAZUN_BROWSER_HEADLESS", "").strip().lower()
    return value in ("1", "true", "yes", "on")


class Browser:
    """A browser session that keeps its profile and its cookies."""

    def __init__(self, session: str | None = None, profile: str | None = None,
                 headless: bool | None = None, proxy: str | None = None,
                 timeout: int | None = None, locale: str | None = None):
        self.session = session or os.environ.get("PARAZUN_BROWSER_SESSION") or DEFAULT_SESSION
        self.profile = os.path.abspath(os.path.expanduser(
            profile or profile_directory()))
        self.headless = headless_default() if headless is None else headless
        self.proxy = proxy if proxy is not None else os.environ.get("PARAZUN_BROWSER_PROXY", "").strip()
        self.timeout = timeout or int(os.environ.get("PARAZUN_BROWSER_TIMEOUT", DEFAULT_TIMEOUT))
        self.locale = locale or os.environ.get("PARAZUN_BROWSER_LOCALE", "").strip()
        self._opened = False

    # -- the command ----------------------------------------------------

    def run(self, *args: str, timeout: int | None = None) -> str:
        """Run one command of the browser and return its stdout."""
        command = command_prefix() + list(args) + ["-s=%s" % self.session]
        try:
            result = subprocess.run(command, capture_output=True, text=True,
                                    timeout=timeout or self.timeout,
                                    env=browser_environment())
        except FileNotFoundError as error:
            raise BrowserError("The browser command was not found: %s" % error) from error
        except subprocess.TimeoutExpired as error:
            raise BrowserError(
                "The browser did not answer in %d seconds: %s"
                % (timeout or self.timeout, " ".join(args))) from error
        if result.returncode != 0:
            raise BrowserError(self._failure_text(result))
        return result.stdout or ""

    @staticmethod
    def _failure_text(result) -> str:
        """The reason of a failure, out of both streams of the command."""
        parts = []
        for stream in (result.stdout, result.stderr):
            text = (stream or "").strip()
            if text:
                parts.append(text)
        message = "\n".join(parts)
        if "Missing X server" in message or "no display" in message.lower():
            message += ("\nThis machine has no display. Run the read with "
                        "PARAZUN_BROWSER_HEADLESS=1, and sign in once on a "
                        "machine with a display.")
        return message[:1200] or "The browser command failed."

    # -- the browser ----------------------------------------------------

    def open(self, url: str) -> str:
        """Start the browser with its profile and open a page."""
        os.makedirs(self.profile, exist_ok=True)
        args = ["open", url, "--profile=%s" % self.profile]
        if self.headless:
            args.append("--headless")
        if self.proxy:
            args.append("--proxy=%s" % self.proxy)
        if self.locale:
            args.append("--locale=%s" % self.locale)
        output = self.run(*args)
        self._opened = True
        return output

    def goto(self, url: str) -> str:
        """Open another page in the same browser."""
        return self.run("goto", url)

    def snapshot(self) -> str:
        """Take a snapshot of the page and return the path of the file."""
        output = self.run("snapshot")
        for line in output.splitlines():
            line = line.strip()
            if line.startswith("[Snapshot]"):
                path = line.strip("[]").split("](")[-1].strip(")")
                if path:
                    return path
        raise BrowserError("The browser took no snapshot: %s" % output.strip()[:400])

    def snapshot_text(self) -> str:
        """Take a snapshot of the page and return what the page says.

        The snapshot is the page as a tree of text. The collection does not
        read that tree with a selector: the agent reads it. A snapshot file
        that cannot be read is an error, never an empty page.
        """
        path = self.snapshot()
        try:
            return Path(path).read_text(encoding="utf-8", errors="replace")
        except OSError as error:
            raise BrowserError("The snapshot file could not be read: %s" % error) from error

    def cookies(self) -> list[dict]:
        """The cookies of the browser."""
        output = self.run("cookie-list")
        return parse_json_output(output, default=[])

    def url(self) -> str:
        """The address of the page the browser is on."""
        output = self.run("url")
        for line in output.splitlines():
            line = line.strip()
            if line.startswith("http"):
                return line
        return output.strip()

    def close(self) -> None:
        """Close the browser."""
        try:
            self.run("close", timeout=30)
        except BrowserError:
            pass
        self._opened = False


def parse_json_output(output: str, default=None):
    """The JSON of a command that answers with JSON.

    The command prints its answer as a JSON document, and a JSON document
    that holds a string prints as a quoted string. The parser tries the
    answer itself, then the string inside it, and then the JSON object that
    the answer carries inside a decoration.
    """
    text = (output or "").strip()
    if not text:
        if default is not None:
            return default
        raise BrowserError("The browser answered with nothing.")
    try:
        value = json.loads(text)
    except ValueError:
        value = None
    if isinstance(value, str):
        try:
            return json.loads(value)
        except ValueError:
            pass
    if value is not None:
        return value
    start = text.find("[")
    end = text.rfind("]")
    if start >= 0 and end > start:
        try:
            return json.loads(text[start:end + 1])
        except ValueError:
            pass
    start = text.find("{")
    end = text.rfind("}")
    if start >= 0 and end > start:
        try:
            return json.loads(text[start:end + 1])
        except ValueError:
            pass
    if default is not None:
        return default
    raise BrowserError("The browser answered with text that is not JSON: %s" % text[:300])
