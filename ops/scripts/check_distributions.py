"""Reject local reference, scratch, environment or unsafe paths in built archives."""

from pathlib import Path, PurePosixPath
import tarfile
import zipfile


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    forbidden = {"ref", "temp", ".venv", ".git", "__pycache__"}
    wheels = list((root / "dist").glob("*.whl"))
    sources = list((root / "dist").glob("*.tar.gz"))
    if not wheels or not sources:
        raise SystemExit("Build both wheel and source distribution before checking")
    for archive in wheels + sources:
        if archive.suffix == ".whl":
            with zipfile.ZipFile(archive) as wheel:
                names = wheel.namelist()
        else:
            with tarfile.open(archive) as source:
                names = source.getnames()
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts or forbidden.intersection(path.parts):
                raise SystemExit(f"Unexpected distribution content in {archive.name}: {name}")
    print(f"Verified {len(wheels)} wheel(s) and {len(sources)} source archive(s)")


if __name__ == "__main__":
    main()
