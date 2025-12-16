# duplicate_finder_main.py
from file_scanner import FileScanner
from duplicate_finder import DuplicateFinder
import json
import matplotlib.pyplot as plt
from collections import Counter


def visualize_duplicates(duplicates):
    extensions = []

    for group in duplicates:
        for file in group:
            ext = file.suffix.lower()
            extensions.append(ext)

    ext_count = Counter(extensions)

    plt.bar(ext_count.keys(), ext_count.values())
    plt.title("Duplicate Files by Extension")
    plt.xlabel("File Type")
    plt.ylabel("Count")
    plt.show()


def main():
    # Load settings
    scanner = FileScanner("settings.json")
    duplicate_finder = DuplicateFinder(scanner)

    print("🔍 Scanning files...")
    duplicates = duplicate_finder.find_duplicates()

    if not duplicates:
        print("✅ No duplicates found!")
        return

    print(f"Found {len(duplicates)} duplicate groups.\n")

    # Show duplicate groups
    for i, group in enumerate(duplicates, start=1):
        print(f"Group {i}:")
        for file in group:
            print("  -", file)
        print()

    # Visualization
    visualize_duplicates(duplicates)

    # Cleanup choice
    print("Choose action: delete / move / archive / skip")
    action = input("Action: ").strip().lower()

    if action in ["delete", "move", "archive"]:
        duplicate_finder.clean_duplicates(duplicates, action)
        print("Cleanup completed. Check logs.csv for details.")

    else:
        print("Skipped cleanup.")


if __name__ == "__main__":
    main()
