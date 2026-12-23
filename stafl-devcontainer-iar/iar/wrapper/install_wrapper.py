import os
import re
import shutil
from pathlib import Path

INSTALL_PATH_ROOTS = [
    Path("/opt/iarsystems"),
    Path("/opt/iar"),
]

INSTALL_REGEX = re.compile(r"^(b|c)xarm(fs)?-.*")

WRAPPER_SCRIPT = Path("/tmp/iccarm")

COMPILER = Path("arm/bin/iccarm")
COMPILER_TARGET = Path("arm/bin/iccarm-orig")

def install_wrapper(install_path: Path) -> None:
    assert install_path.exists()

    compiler_path_resolved = install_path / COMPILER
    compiler_target_path_resolved = install_path / COMPILER_TARGET

    shutil.move(str(compiler_path_resolved), str(compiler_target_path_resolved))
    shutil.copy(str(WRAPPER_SCRIPT), str(compiler_path_resolved))
    os.chmod(compiler_path_resolved, 0o755)

def main():
    assert WRAPPER_SCRIPT.exists()

    install_paths: list[Path] = []
    for path_root in INSTALL_PATH_ROOTS:
        if not path_root.exists():
            continue

        install_paths.extend([install for install in path_root.iterdir() if INSTALL_REGEX.match(install.name)])

    for install in install_paths:
        install_wrapper(install)


if __name__ == "__main__":
    main()
