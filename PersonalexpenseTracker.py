import json
import os
import datetime

# File names
data_file = "my_expenses.json"
budget_file = "budget.txt"

class Tracker:
    def __init__(self):
        self.expenses = []
        self.limit = 0.0
        self.load_files()

    def load_files(self):
        # Load expenses
        if os.path.exists(data_file):
            try:
                with open(data_file, 'r') as f:
                    self.expenses = json.load(f)
            except:
                self.expenses = []
        
        # Load budget
        if os.path.exists(budget_file):
            try:
                with open(budget_file, 'r') as f:
                    self.limit = float(f.read())
            except:
                self.limit = 0.0

    def save_everything(self):
        # Save expense list
        with open(data_file, 'w') as f:
            json.dump(self.expenses, f, indent=4)
        
        # Save budget
        with open(budget_file, 'w') as f:
            f.write(str(self.limit))

    def set_limit(self):
        print("\n--- Set Monthly Limit ---")
        try:
            val = float(input("Enter max budget: "))
            if val > 0:
                self.limit = val
                self.save_everything()
                print("Budget updated.")
            else:
                print("Value must be positive.")
        except:
            print("Invalid number.")

    def add_new(self):
        print("\n--- Add Expense ---")
        try:
            amt = float(input("Amount: "))
            
            print("1. Food")
            print("2. Travel")
            print("3. Bills")
            print("4. Other")
            
            c = input("Choose category (1-4): ")
            cat = "Other"
            if c == "1": cat = "Food"
            elif c == "2": cat = "Travel"
            elif c == "3": cat = "Bills"
            
            note = input("Description: ")
            d = datetime.date.today().strftime("%Y-%m-%d")
            
            # Create dictionary
            item = {
                "amount": amt,
                "category": cat,
                "note": note,
                "date": d
            }
            
            self.expenses.append(item)
            self.save_everything()
            print("Saved.")
            
            # Check if over budget
            self.check_limit()
            
        except:
            print("Error: Enter a valid number.")

    def check_limit(self):
        if self.limit > 0:
            total = 0
            for x in self.expenses:
                total += x['amount']
            
            if total > self.limit:
                print("WARNING: You are over budget!")
            elif total > (self.limit * 0.9):
                print("Careful: You used 90% of budget.")

    def show_report(self):
        if len(self.expenses) == 0:
            print("\nNo data found.")
            return

        total = 0
        cats = {}
        
        print("\n=== EXPENSE REPORT ===")
        
        for x in self.expenses:
            total += x['amount']
            c = x['category']
            if c in cats:
                cats[c] += x['amount']
            else:
                cats[c] = x['amount']
        
        print(f"Total Spent: {total}")
        
        if self.limit > 0:
            rem = self.limit - total
            print(f"Budget Left: {rem}")

        print("\nBy Category:")
        for c in cats:
            print(f"- {c}: {cats[c]}")

    def delete_last(self):
        if len(self.expenses) > 0:
            self.expenses.pop()
            self.save_everything()
            print("Last entry deleted.")
        else:
            print("Nothing to delete.")

# Main loop
def main():
    t = Tracker()
    
    while True:
        print("\n1. Add Expense")
        print("2. View Report")
        print("3. Set Budget")
        print("4. Delete Last")
        print("5. Exit")
        
        op = input("Enter option: ")
        
        if op == '1':
            t.add_new()
        elif op == '2':
            t.show_report()
        elif op == '3':
            t.set_limit()
        elif op == '4':
            t.delete_last()
        elif op == '5':
            print("Bye.")
            break
        else:
            print("Wrong option.")

if __name__ == "__main__":
    main()
