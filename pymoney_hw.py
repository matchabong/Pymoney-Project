import sys
class Record:
    """Represent a single expense or income record"""
    def __init__(self, category, description, amount):
        """Initialize a Record with category, description, and amount."""
        self._category = category
        self._description = description
        self._amount = amount

    @property
    def category(self):
        """Getter for category"""
        return self._category

    @property
    def description(self):
        """Getter for description"""
        return self._description

    @property
    def amount(self):
        """Getter for amount"""
        return self._amount

class Categories:
    """Maintain the category hierarchy"""
    def __init__(self):
        """Initialize categories"""
        self._categories = [
            'expense', [
                'food', ['breakfast', 'lunch', 'dinner', 'snack', 'drink'],
                'transportation', ['bus', 'train', 'electric bike', 'taxi', 'uber'],
                'entertainment', ['movies', 'games', 'concerts', 'karaoke', 'streaming'],
                'education', ['books', 'tuition', 'online_courses', 'stationary'],
                'shopping', ['clothes', 'electronics', 'accessories', 'shoes'],
                'health', ['medicine', 'clinic', 'fitness', 'supplements'],
                'living', ['rent', 'utilities', ['water', 'electricity', 'internet', 'phone']],
                'others', ['gift', 'donation']
            ],
            'income', ['part_time', 'scholarship', 'family', 'bonus']
        ]

    def view(self, categories=None, level=0):
        """Recursively print all categories with indentation"""
        if categories is None:
            categories = self._categories
        if isinstance(categories, list):
            for item in categories:
                self.view(item, level + 1)
        else:
            print("  " * (level - 1) + "- " + categories)

    def is_category_valid(self, target, categories=None):
        """Recursively check if a category exists"""
        if categories is None:
            categories = self._categories
        if isinstance(categories, list):
            return any(self.is_category_valid(target, item) for item in categories)
        return categories == target

    def find_subcategories(self, category):
        """Return a flat list of the target category and its subcategories using a generator"""
        def find_subcategories_gen(category, categories, found=False):
            # Recursive generator that yields the target category and its subcategories
            if isinstance(categories, list):
                for index, child in enumerate(categories):
                    if child == category and index + 1 < len(categories) and isinstance(categories[index + 1], list):
                        yield child
                        yield from find_subcategories_gen(category, categories[index + 1], found=True)
                    else:
                        yield from find_subcategories_gen(category, child, found)
            else:
                if categories == category or found:
                    yield categories
        return list(find_subcategories_gen(category, self._categories))

class Records:
    """Maintain all records and the initial amount of money"""
    def __init__(self):
        """Load records from file """
        self._records = []
        try:
            with open('records.txt', 'r') as f:
                self._initial_money = int(f.readline().strip())
                lines = f.readlines()
                for line in lines:
                    cat, desc, amt = line.strip().rsplit(' ', 2)
                    self._records.append(Record(cat, desc, int(amt)))
                print(f"Previous records loaded. Current money: {self._initial_money}")
        except FileNotFoundError:
            while True:
                try:
                    self._initial_money = int(input("How much money do you have? ").strip())
                    break
                except ValueError:
                    sys.stderr.write("Please enter a valid number.\n")
        except PermissionError:
            sys.stderr.write("Permission denied when opening records.txt\n")
            self._initial_money = 0
        except Exception as e:
            sys.stderr.write(f"Unexpected error: {e}\n")
            self._initial_money = 0

    def add(self, record_string, categories):
        """Add records from user Input"""
        try:
            entries = record_string.split(',')
            for entry in entries:
                entry = entry.strip()
                if not entry:
                    continue
                try:
                    cat, desc, amt = entry.rsplit(' ', 2)
                    amt = int(amt)
                    if not categories.is_category_valid(cat):
                        print("The specified category is not in the category list.")
                        print("Check categories with: view categories")
                        print("Fail to add a record.")
                        continue
                    self._records.append(Record(cat, desc, amt))
                except ValueError:
                    sys.stderr.write(f"Invalid record format: {entry}\n")
        except Exception as e:
            sys.stderr.write(f"Unexpected error while adding record: {e}\n")

    def view(self):
        """Display all records and the current money"""
        print("\nHere's your expense and income records:")
        print("Category        Description            Amount")
        print("============== ====================  ========")
        balance = self._initial_money
        for r in self._records:
            print(f"{r.category:<14} {r.description:<20} {r.amount:>6}")
            balance += r.amount
        print("==============================================")
        print(f"Now you have {balance} dollars.")

    def delete(self, target):
        """Delete a record by number, description, or category"""
        if not self._records:
            print("No records to delete.")
            return
        for i, r in enumerate(self._records, start=1):
            # Show all records
            print(f"{i}. {r.category} {r.description} {r.amount}")  
        # Check if target is a number (delete by index)
        if target.isdigit():
            idx = int(target) - 1
            if 0 <= idx < len(self._records):
                deleted = self._records.pop(idx)
                print(f"Deleted record: {deleted.category} {deleted.description} {deleted.amount}")
            else:
                sys.stderr.write("Invalid record number.\n")
        else:
            # Delete by description or category
            found = False
            to_remove = []
            for r in self._records:
                if r.description == target or r.category == target:
                    to_remove.append(r)
            if to_remove:
                for r in to_remove:
                    self._records.remove(r)
                    print(f"Deleted record: {r.category} {r.description} {r.amount}")
                found = True
            if not found:
                sys.stderr.write("No matching description or category found.\n")

    def find(self, target_categories, category_name):
        """Display records whose categories are in target_categories list"""
        filtered = (r for r in self._records if r.category in target_categories)
        print(f"\nHere are records under '{category_name}':")
        print("Category        Description            Amount")
        print("============= ====================  =======")
        total = 0
        for r in filtered:
            print(f"{r.category:<14} {r.description:<20} {r.amount:>6}")
            total += r.amount
        print("============================================")
        print(f"The total amount above is {total}.")

    def save(self):
        """Save the initial money and all records to 'records.txt'"""
        try:
            with open('records.txt', 'w') as f:
                f.write(str(self._initial_money) + '\n')
                for r in self._records:
                    f.write(f"{r.category} {r.description} {r.amount}\n")
            print("Records saved to 'records.txt'.")
        except Exception as e:
            sys.stderr.write(f"Unexpected error during save: {e}\n")

def main():
    """Main loop"""
    categories = Categories()
    has_money = input("Do you have money? (yes/no) ").strip()
    if has_money == "no":
        print("lol find money then")
        exit()
    records = Records()
    while True:
        try:
            command = input(
                "\nWhat do you want to do (add / view / delete / view categories / find / exit)? "
            ).strip()
            if command == 'add':
                print('Add records with "category description amount"')
                record_input = input()
                records.add(record_input, categories)

            elif command == 'view':
                records.view()

            elif command == 'delete':
                target = input("Enter record number or description: ")
                records.delete(target)

            elif command == 'view categories':
                categories.view()

            elif command == 'find':
                category = input("Which category do you want to find? ")
                target_categories = categories.find_subcategories(category)
                if not target_categories:
                    print("Category not found.")
                else:
                    records.find(target_categories, category_name=category)

            elif command == 'exit':
                records.save()
                print("Have a good day! Goodbye\n")
                break

            else:
                sys.stderr.write("Invalid command. Try again.\n")

        except KeyboardInterrupt:
            sys.stderr.write("\nProgram interrupted. Saving before exit...\n")
            records.save()
            break

if __name__ == "__main__":
    main()