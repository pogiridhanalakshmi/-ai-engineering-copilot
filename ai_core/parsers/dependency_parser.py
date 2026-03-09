# ai_core/parsers/dependency_parser.py

import json
from pathlib import Path
from typing import List


class DependencyParser:

    def parse_requirements(self, file_path: str) -> List[str]:
        dependencies = []

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                for line in f:
                    clean_line = line.strip()
                    if clean_line and not clean_line.startswith("#"):
                        dependencies.append(clean_line)
        except FileNotFoundError:
            pass

        return dependencies

    def parse_package_json(self, file_path: str) -> List[str]:
        dependencies = []

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

                deps = data.get("dependencies", {})
                dev_deps = data.get("devDependencies", {})

                dependencies.extend(list(deps.keys()))
                dependencies.extend(list(dev_deps.keys()))
        except FileNotFoundError:
            pass

        return dependencies