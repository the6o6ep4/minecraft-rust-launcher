"""Перевірка конфігу сервера Arclight 1.20.1 (Задача 1.1).

Використання: python3 tools/check_runtime.py server/runtime
Повертає код 1 і список помилок, якщо конфіг небезпечний або неповний.
"""
import re
import sys
from pathlib import Path

REQUIRED_JAVA = "17"
# Ключ -> обов'язкове значення (None = ключ має бути, значення будь-яке).
REQUIRED_PROPS = {
    "online-mode": "true",            # лише ліцензійні акаунти
    "enforce-secure-profile": "true",
    "white-list": "true",             # до Етапу 3 пускаємо лише своїх
    "server-port": None,
    "level-name": None,
}
START_SCRIPTS = ("start.bat", "start.sh")


def read_props(path: Path) -> dict[str, str]:
    props = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            props[key.strip()] = value.strip()
    return props


def check(runtime_dir: Path) -> list[str]:
    runtime_dir = Path(runtime_dir)
    errors = []
    props_file = runtime_dir / "server.properties"
    if not props_file.exists():
        return [f"немає {props_file}"]
    props = read_props(props_file)
    for key, expected in REQUIRED_PROPS.items():
        if key not in props:
            errors.append(f"server.properties: немає ключа {key}")
        elif expected is not None and props[key] != expected:
            errors.append(f"server.properties: {key}={props[key]}, має бути {expected}")
    for name in START_SCRIPTS:
        script = runtime_dir / name
        if not script.exists():
            errors.append(f"немає {name}")
            continue
        m = re.search(r"REQUIRED_JAVA=(\d+)", script.read_text(encoding="utf-8"))
        if not m or m.group(1) != REQUIRED_JAVA:
            errors.append(f"{name}: має вимагати Java {REQUIRED_JAVA}")
        if name.endswith(".bat") and '\\"' in script.read_text(encoding="utf-8"):
            errors.append(f'{name}: cmd.exe не підтримує \\" у лапках (ламає findstr і >nul)')
    return errors


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "server/runtime")
    problems = check(target)
    for p in problems:
        print("✗", p)
    if not problems:
        print("✓ конфіг сервера в порядку")
    sys.exit(1 if problems else 0)
