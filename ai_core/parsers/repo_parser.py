# ai_core/parsers/repo_parser.py

import os
from pathlib import Path
from typing import Dict


class RepoParser:

    def __init__(self, base_path: str):
        self.base_path = Path(base_path)

    def parse_repository(self) -> Dict[str, str]:
        """
        Returns dictionary:
        {
            "relative/path/file.py": "file content"
        }
        """
        repo_data = {}

        for root, _, files in os.walk(self.base_path):
            for file in files:
                file_path = Path(root) / file

                if self._is_supported_file(file):
                    relative_path = file_path.relative_to(self.base_path)

                    try:
                        with open(file_path, "r", encoding="utf-8") as f:
                            repo_data[str(relative_path)] = f.read()
                    except Exception:
                        continue

        return repo_data

    def _is_supported_file(self, filename: str) -> bool:
        supported_extensions = [".py", ".js", ".ts", ".json", ".md"]
        return any(filename.endswith(ext) for ext in supported_extensions)