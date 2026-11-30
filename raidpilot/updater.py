"""Updates through GitHub releases. Downloads only from GitHub and verifies the checksum if there is one."""
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

from .version import REPO, VERSION

API = f"https://api.github.com/repos/{REPO}/releases/latest"
LATEST_PAGE = f"https://github.com/{REPO}/releases/latest"
SOURCE_ASSET = "RaidPilot-source.zip"
SETUP_SUFFIX = "-Setup.exe"
ROOT_FILES = {"requirements.txt", "START.bat", "BUILD.bat", "README.md", "main.py"}
MAX_DOWNLOAD = 400 * 1024 * 1024


class UpdateError(Exception):
    pass


def version_tuple(text: str) -> tuple:
    parts = []
    for piece in text.strip().lstrip("vV").split("."):
        digits = "".join(c for c in piece if c.isdigit())
        parts.append(int(digits or 0))
    return tuple(parts + [0] * (3 - len(parts)))


def is_newer(remote: str, local: str = VERSION) -> bool:
    return version_tuple(remote) > version_tuple(local)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # the address of the forwarding is all that is wanted


def announced(opener=None):
    """The number of the latest release, read from the address its web page forwards to. Unlike
    check() this does not count against GitHub's limit of 60 questions an hour."""
    opener = opener or urllib.request.build_opener(_NoRedirect).open
    request = urllib.request.Request(LATEST_PAGE, method="HEAD", headers={"User-Agent": "RaidPilot"})
    try:
        with opener(request, timeout=10):
            return None
    except urllib.error.HTTPError as exc:
        if exc.code in (301, 302, 303, 307, 308):
            _, found, tag = str(exc.headers.get("Location", "")).partition("/releases/tag/")
            return tag.lstrip("vV") if found else None
        raise UpdateError(f"GitHub answered with error {exc.code}.") from exc
    except OSError as exc:
        raise UpdateError("No connection to GitHub.") from exc


def check(opener=urllib.request.urlopen):
    """A newer version as dict, or None."""
    request = urllib.request.Request(API, headers={"Accept": "application/vnd.github+json", "User-Agent": "RaidPilot"})
    try:
        with opener(request, timeout=10) as response:
            release = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:  # nothing released yet
            return None
        raise UpdateError(f"GitHub answered with error {exc.code}.") from exc
    except (OSError, ValueError) as exc:
        raise UpdateError("No connection to GitHub.") from exc
    tag = str(release.get("tag_name", ""))
    if not tag or not is_newer(tag):
        return None
    return {
        "version": tag.lstrip("vV"),
        "notes": str(release.get("body") or "")[:600],
        "assets": [{"name": a.get("name", ""), "url": a.get("browser_download_url", ""), "digest": a.get("digest") or ""}
                   for a in release.get("assets", [])],
    }


def pick_asset(info: dict, frozen: bool):
    for asset in info["assets"]:
        if (frozen and asset["name"].endswith(SETUP_SUFFIX)) or (not frozen and asset["name"] == SOURCE_ASSET):
            return asset
    raise UpdateError("The new version has no matching file.")


def download(asset: dict, opener=urllib.request.urlopen) -> bytes:
    url = urllib.parse.urlparse(asset["url"])
    if url.scheme != "https" or url.hostname != "github.com" or not url.path.startswith(f"/{REPO}/releases/download/"):
        raise UpdateError("Unexpected download address, update cancelled.")
    request = urllib.request.Request(asset["url"], headers={"User-Agent": "RaidPilot"})
    try:
        with opener(request, timeout=60) as response:
            data = response.read(MAX_DOWNLOAD)
    except OSError as exc:
        raise UpdateError("Download failed.") from exc
    digest = asset.get("digest", "")
    if digest.startswith("sha256:") and hashlib.sha256(data).hexdigest() != digest[7:]:
        raise UpdateError("Checksum mismatch, update cancelled.")
    return data


def extract_source(data: bytes, target: Path) -> int:
    """Takes the program files out of the zip. Everything else is ignored."""
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile as exc:
        raise UpdateError("The update package is damaged.") from exc
    files = {}
    for member in archive.infolist():
        if member.is_dir():
            continue
        path = PurePosixPath(member.filename)
        if path.is_absolute() or ".." in path.parts or "\\" in member.filename or ":" in member.filename:
            raise UpdateError("The update package contains invalid paths.")
        if (len(path.parts) == 1 and path.name in ROOT_FILES) or (len(path.parts) > 1 and path.parts[0] == "raidpilot"):
            files[path] = archive.read(member)
    if PurePosixPath("raidpilot/version.py") not in files:
        raise UpdateError("The update package is incomplete.")
    for path, content in files.items():
        destination = target.joinpath(*path.parts)
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_name(destination.name + ".new")
        temporary.write_bytes(content)
        temporary.replace(destination)
    return len(files)


def _launch_setup(setup: Path) -> None:
    if sys.platform == "win32":
        import ctypes

        ctypes.windll.kernel32.SetDllDirectoryW(None)  # the installer must not load our libraries
    # The installer starts the new version itself, which must not take over this program's settings
    subprocess.Popen([str(setup), "/SILENT", "/SUPPRESSMSGBOXES", "/CLOSEAPPLICATIONS", "/NORESTARTAPPLICATIONS"],
                     env={**os.environ, "PYINSTALLER_RESET_ENVIRONMENT": "1"})


def fetch(info: dict) -> bytes:
    """The file of the new version that fits this copy of the program."""
    return download(pick_asset(info, bool(getattr(sys, "frozen", False))))


def install(info: dict, downloaded=None, data: bytes | None = None) -> str:
    """Returns 'exit' (installer is running) or 'restart' (files replaced). data: the file, if it
    was fetched before. downloaded is called once the new version is here and about to be installed."""
    frozen = bool(getattr(sys, "frozen", False))
    data = data or fetch(info)
    if downloaded:
        downloaded()
    if frozen:
        setup = Path(tempfile.mkdtemp(prefix="raidpilot-")) / f"RaidPilot-{info['version']}{SETUP_SUFFIX}"
        setup.write_bytes(data)
        _launch_setup(setup)
        return "exit"
    extract_source(data, Path(__file__).resolve().parent.parent)
    return "restart"
