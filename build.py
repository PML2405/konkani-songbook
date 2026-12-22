"""Build the static Pages files and both PDF editions from the repository alone."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
for tool in ("website", "book", "print_lyrics", "check"):
    subprocess.run(
        [sys.executable, root / "tools" / (tool + ".py")], cwd=root, check=True
    )
