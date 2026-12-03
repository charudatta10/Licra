"""Assemble a same-origin Pyodide runtime; never execute downloaded build scripts."""
import base64
import hashlib
import io
from pathlib import Path
import shutil
import tarfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
URL = "https://registry.npmjs.org/pyodide/-/pyodide-0.27.7.tgz"
INTEGRITY = "RUSVJlhQdfWfgO9hVHCiXoG+nVZQRS5D9FzgpLJ/VcgGBLSAKoPL8kTiOikxbHQm1kRISeWUBdulEgO26qpSRA=="


def build():
    with urlopen(URL, timeout=90) as response:
        archive = response.read()
    if base64.b64encode(hashlib.sha512(archive).digest()).decode() != INTEGRITY:
        raise ValueError("Pyodide package checksum mismatch")
    runtime = SITE / "runtime"
    runtime.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        for name in ("pyodide.mjs", "pyodide.asm.js", "pyodide.asm.wasm", "python_stdlib.zip",
                     "pyodide-lock.json", "README.md"):
            (runtime / name).write_bytes(tar.extractfile("package/" + name).read())
    shutil.copytree(ROOT / "static", SITE, dirs_exist_ok=True)
    shutil.copyfile(ROOT / "src/licra/__init__.py", SITE / "licra.py")
    shutil.copyfile(ROOT / "LICENSE.md", SITE / "LICENSE.md")


if __name__ == "__main__":
    build()
