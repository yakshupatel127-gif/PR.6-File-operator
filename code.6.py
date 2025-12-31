from datetime import datetime

class JournalManager:
    def __init__(self, filename="journal.txt"):
        self.filename = filename

    def add_entry(self):
        try:
            entry = input("Enter your journal entry:\n")
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            with open(self.filename, "a") as file:
                file.write(f"[{timestamp}]\n{entry}\n\n")

            print("Entry added successfully!")

        except PermissionError:
            print("Error: Permission denied while writing to the file.")

    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                content = file.read()

                if content.strip() == "":
                    print("No journal entries found. Start by adding a new entry!")
                else:
                    print("\nYour Journal Entries:")
                    print("-" * 40)
                    print(content)

        except FileNotFoundError:
            print("No journal entries found. Start by adding a new entry!")

    def search_entries(self):
        try:
            keyword = input("Enter a keyword or date to search: ").lower()
            found = False

            with open(self.filename, "r") as file:
                lines = file.readlines()

            print("\nMatching Entries:")
            print("-" * 40)

            for line in lines:
                if keyword in line.lower():
                    print(line.strip())
                    found = True

            if not found:
                print(f"No entries were found for the keyword: {keyword}")

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")

    def delete_entries(self):
        confirm = input("Are you sure you want to delete all entries? (yes/no): ").lower()

        if confirm == "yes":
            try:
                open(self.filename, "w").close()
                print("All journal entries have been deleted.")

            except PermissionError:
                print("Error: Permission denied while deleting the file.")
        else:
            print("Delete operation cancelled.")

def main():
    manager = JournalManager()

    while True:
        print("\n---Welcome to Personal Journal Manager!---")
        print("Please select an option:")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                manager.add_entry()
            elif choice == 2:
                manager.view_entries()
            elif choice == 3:
                manager.search_entries()
            elif choice == 4:
                manager.delete_entries()
            elif choice == 5:
                print("Thank you for using Personal Journal Manager. Goodbye!,have a nice day!")
                break
            else:
                print("Invalid option. Please select a valid option from the menu.")

        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()