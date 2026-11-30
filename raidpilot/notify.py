"""Optional status messages to your own Discord webhook."""
import json
import threading
import urllib.request


COLOUR = 0xF5A524


def send(url: str, text: str, log=None, wait: bool = False, embed: dict | None = None):
    if not url:
        return None

    message = {"username": "RaidPilot"}
    if embed:
        message["embeds"] = [embed]
    else:
        message["content"] = text[:1900]

    def work():
        request = urllib.request.Request(
            url,
            data=json.dumps(message).encode("utf-8"),
            headers={"Content-Type": "application/json", "User-Agent": "RaidPilot"},
        )
        try:
            urllib.request.urlopen(request, timeout=10).close()
            return True
        except OSError as exc:
            if log:
                log(f"Discord message failed: {exc}", "warn")
            return False

    if wait:
        return work()
    threading.Thread(target=work, daemon=True).start()
    return None


def short(number: int) -> str:
    if number >= 1_000_000:
        return f"{number / 1_000_000:.1f}M"
    if number >= 1_000:
        return f"{number / 1_000:.0f}k"
    return str(number)


def duration(seconds: int) -> str:
    hours, minutes = seconds // 3600, seconds % 3600 // 60
    return f"{hours}h {minutes}m" if hours else f"{minutes}m"


def report(title: str, session: dict, before: dict | None = None, extra: dict | None = None) -> dict:
    """A Discord card with what was farmed. session: the statistics of this run; before: the same at
    the last report, to say what is new since then; extra: more fields as name -> text."""
    runtime = session["runtime"]

    def loot(key: str) -> str:
        lines = [f"**{short(session[key])}**"]
        if before is not None:
            lines.append(f"+{short(session[key] - before[key])} since the last report")
        if runtime >= 60:
            lines.append(f"{short(session[key] * 3600 // runtime)} per hour")
        return "\n".join(lines)

    attacks = str(session["attacks"])
    if before is not None:
        attacks += f" (+{session['attacks'] - before['attacks']})"
    fields = [("Gold", loot("gold")), ("Elixir", loot("elixir")), ("Dark Elixir", loot("dark")),
              ("Attacks", attacks), ("Villages searched", str(session["searches"])),
              ("Walls upgraded", str(session["walls"])), *(extra or {}).items()]
    return {"title": title, "color": COLOUR, "footer": {"text": f"Running for {duration(runtime)}"},
            "fields": [{"name": name, "value": value, "inline": True} for name, value in fields]}

