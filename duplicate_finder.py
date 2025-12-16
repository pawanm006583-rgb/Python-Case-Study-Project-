# duplicate_finder.py
from collections import defaultdict
import csv
import shutil
import os
from datetime import datetime


class DuplicateFinder:
    def __init__(self, file_scanner, log_path="logs.csv"):
        self.scanner = file_scanner
        self.log_path = log_path

    def find_duplicates(self):
        """Return groups of duplicate files based on hash."""
        files = self.scanner.scan_directory()
        hash_map = defaultdict(list)

        for file in files:
            file_hash = self.scanner.compute_hash(file)
            hash_map[file_hash].append(file)

        duplicates = [file_list for file_list in hash_map.values() if len(file_list) > 1]
        return duplicates

    def log_action(self, action, file_path, duplicate_of):
        """Write logs to CSV."""
        with open(self.log_path, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now(),
                action,
                str(file_path),
                str(duplicate_of)
            ])

    def clean_duplicates(self, duplicates, action="delete", archive_dir="archive"):
        """
        action: delete, move, archive
        """
        if action not in ["delete", "move", "archive"]:
            raise ValueError("Invalid action selected.")

        os.makedirs(archive_dir, exist_ok=True)

        for group in duplicates:
            original = group[0]

            for duplicate in group[1:]:
                if action == "delete":
                    os.remove(duplicate)
                elif action == "move":
                    shutil.move(duplicate, archive_dir)
                elif action == "archive":
                    shutil.make_archive("duplicates_backup", "zip", duplicate)

                self.log_action(action, duplicate, original)
