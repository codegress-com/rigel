"""Run one unittest from a specific project file and report framework evidence."""

import importlib.util
import json
from pathlib import Path
import sys
import unittest


def main() -> int:
    filename, name, report = sys.argv[1:]
    path = Path(filename).resolve()
    sys.path[:0] = [str(Path.cwd()), str(path.parent)]
    spec = importlib.util.spec_from_file_location("rigel_scenario_test", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    suite = unittest.defaultTestLoader.loadTestsFromName(name, module)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.testsRun != 1 or not result.wasSuccessful() or result.skipped or result.expectedFailures:
        return 1
    Path(report).write_text(json.dumps({"tests": [{"file": filename, "name": name}]}) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
