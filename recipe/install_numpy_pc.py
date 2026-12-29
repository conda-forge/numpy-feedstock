# `numpy.pc` is installed in site-packages, where `pkgconf` does not look by default.
# Add a copy in the standard location, with the path to the headers adjusted. A symlink
# does not work, as the paths in the file are relative to the directory it is found in.
import os
import re
from pathlib import Path

numpy_core = Path(os.environ["SP_DIR"], "numpy", "_core")
# `prefix` in numpy.pc is two levels above the directory containing the file
prefix = Path(os.environ["LIBRARY_PREFIX" if os.name == "nt" else "PREFIX"])
includedir = Path(os.path.relpath(numpy_core / "include", prefix)).as_posix()

text, count = re.subn(
    r"^includedir=.*$",
    lambda _: "includedir=${prefix}/" + includedir,
    (numpy_core / "lib" / "pkgconfig" / "numpy.pc").read_text(),
    flags=re.MULTILINE,
)
assert count == 1, text

target = prefix / "lib" / "pkgconfig" / "numpy.pc"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(text, newline="\n")
