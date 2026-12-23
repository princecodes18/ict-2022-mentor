"""Build dist/ict-2022-mentor-<version>.zip and its .sha256 from release-files.txt only."""
import hashlib
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent


def build(out):
    version = (REPO / "VERSION").read_text(encoding="utf-8").strip()
    stem = f"ict-2022-mentor-{version}"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{stem}.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name in (REPO / "release-files.txt").read_text(encoding="utf-8").split():
            info = zipfile.ZipInfo(f"{stem}/{name}", (2022, 1, 1, 0, 0, 0))  # fixed date: same files, same contents
            info.external_attr, info.compress_type = 0o644 << 16, zipfile.ZIP_DEFLATED
            z.writestr(info, (REPO / name).read_bytes())
    (out / f"{stem}.zip.sha256").write_bytes(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n".encode())
    return path


if __name__ == "__main__":
    print(build(REPO / "dist"))
