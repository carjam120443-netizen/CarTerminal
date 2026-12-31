from pathlib import Path
import json

APP_DIR = Path.home() / ".config" / "carterminal"
CONFIG_FILE = APP_DIR / "config.json"

DEFAULTS = {
    "font": "JetBrains Mono 11",
    "scrollback_lines": 10000,
    "theme": "dark",
}


def load():
    APP_DIR.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        return {**DEFAULTS, **data}
    except (OSError, json.JSONDecodeError):
        return DEFAULTS.copy()


def save(data):
    APP_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
