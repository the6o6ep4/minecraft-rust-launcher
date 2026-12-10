import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_runtime import check  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
RUNTIME = REPO / "server" / "runtime"


@pytest.fixture
def runtime(tmp_path):
    dst = tmp_path / "runtime"
    shutil.copytree(RUNTIME, dst)
    return dst


def set_prop(runtime, key, value):
    p = runtime / "server.properties"
    lines = [l for l in p.read_text(encoding="utf-8").splitlines() if not l.startswith(key + "=")]
    lines.append(f"{key}={value}")
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_repo_runtime_passes():
    assert check(RUNTIME) == []


def test_online_mode_false_is_rejected(runtime):
    set_prop(runtime, "online-mode", "false")
    assert any("online-mode" in e for e in check(runtime))


def test_missing_required_key_is_reported(runtime):
    p = runtime / "server.properties"
    p.write_text("\n".join(l for l in p.read_text(encoding="utf-8").splitlines()
                           if not l.startswith("enforce-secure-profile=")) + "\n", encoding="utf-8")
    assert any("enforce-secure-profile" in e for e in check(runtime))


@pytest.mark.parametrize("script", ["start.bat", "start.sh"])
def test_start_script_must_use_java_17(runtime, script):
    s = runtime / script
    s.write_text(s.read_text(encoding="utf-8").replace("17", "21"), encoding="utf-8")
    assert any(script in e and "17" in e for e in check(runtime))


def test_world_and_logs_are_gitignored():
    ignore = (RUNTIME / ".gitignore").read_text(encoding="utf-8").split()
    for entry in ["world/", "logs/", "eula.txt", "*.jar"]:
        assert entry in ignore


def test_bat_has_no_backslash_quote(runtime):
    # cmd.exe не розуміє \" — лапки збиваються, і ">nul" стає аргументом findstr.
    s = runtime / "start.bat"
    s.write_text(s.read_text(encoding="utf-8") + '\nfindstr /c:"a \\"b" >nul\n', encoding="utf-8")
    assert any("start.bat" in e and '\\"' in e for e in check(runtime))


def test_repo_bat_has_no_backslash_quote():
    assert '\\"' not in (RUNTIME / "start.bat").read_text(encoding="utf-8")
