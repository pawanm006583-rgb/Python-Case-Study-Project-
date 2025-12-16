# file_scanner.py
import hashlib
from pathlib import Path
import json


class FileScanner:
    def __init__(self, settings_path="settings.json"):
        self.settings = self.load_settings(settings_path)
        self.root_paths = self.settings["root_paths"]
        self.algorithm = self.settings["hash_algorithm"]
        self.follow_symlinks = self.settings["follow_symlinks"]
        self.min_size = self.settings["min_file_size_bytes"]

    def load_settings(self, path):
        with open(path, "r") as f:
            return json.load(f)

    def compute_hash(self, file_path, chunk_size=8192):
        """Compute hash using selected algorithm."""
        h = hashlib.new(self.algorithm)

        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(chunk_size), b""):
                h.update(chunk)
        return h.hexdigest()

    def scan_directory(self):
        """Recursively scan all files from root paths."""
        files = []

        for root in self.root_paths:
            for filepath in Path(root).rglob("*"):
                if filepath.is_file() and filepath.stat().st_size >= self.min_size:
                    files.append(filepath)

        return files
