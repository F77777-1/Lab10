"""
Program: Lab 10 - Word Analyzer
Author: Fatima Abdul
Purpose: This program lets the user choose a text file and counts how many times each word appears.
Starter Code: None
Date: July 2026
"""

from pathlib import Path
import string


class WordAnalyzer:

    def __init__(self, filepath):

        self.__filepath = Path(filepath)
        self.__frequencies = {}

    def process_file(self):

        try:

            if not self.__filepath.exists():
                raise FileNotFoundError

            table = str.maketrans("", "", string.punctuation)

            with self.__filepath.open("r", encoding="utf-8") as file:

                for line in file:

                    line = line.lower()
                    line = line.translate(table)

                    words = line.split()

                    for word in words:

                        if word in self.__frequencies:
                            self.__frequencies[word] = self.__frequencies[word] + 1
                        else:
                            self.__frequencies[word] = 1

            return True

        except FileNotFoundError:
            print("File not found.")
            return False

    def print_report(self):

        words = list(self.__frequencies.keys())
        words.sort()

        print()

        for word in words:
            print(word, "::", self.__frequencies[word])


def main():

    current_folder = Path.cwd()

    files = {
        "1": current_folder / "princess_mars.txt",
        "2": current_folder / "Tarzan.txt",
        "3": current_folder / "treasure_island.txt",
        "4": current_folder / "monte_cristo.txt"
    }

    names = {
        "1": "Princess of Mars",
        "2": "Tarzan",
        "3": "Treasure Island",
        "4": "Monte Cristo"
    }

    choice = ""

    while choice != "5":

        print("\n--- Word Analyzer ---")
        print("Please select a file to analyze:")
        print("1. Princess of Mars")
        print("2. Tarzan")
        print("3. Treasure Island")
        print("4. Monte Cristo")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "5":
            print("Goodbye!")

        elif choice in files:

            print("\nProcessing '" + files[choice].name + "'...")

            analyzer = WordAnalyzer(files[choice])

            success = analyzer.process_file()

            if success:
                analyzer.print_report()

            input("\nPress Enter to return to the menu...")

        else:

            print("\nInvalid choice. Please select from 1-5.")
            input("Press Enter to return to the menu...")


if __name__ == "__main__":
    main()