"""Run the automated checks for Python Project 2 — Study Session Planner."""

import sys
from pathlib import Path
import unittest


def main():
    project_dir = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(project_dir))
    suite = unittest.defaultTestLoader.discover(str(project_dir / "tests"))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
