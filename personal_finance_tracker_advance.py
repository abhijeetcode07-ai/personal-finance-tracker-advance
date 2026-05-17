import re

class Transaction:
    def __init__(self, type, amount, date, description):
        self.type = type
        self.amount = amount
        self.date = date
        self.description = description

    def __str__(self):
        return f"{self.amount}Rs spent on {self.date} to {self.description}."

class Income(Transaction):
    def __init__(self, type, amount, date, description, source):
        super().__init__(type, amount, date, description)
        self.source = source

    def __str__(self):
        return f"{self.amount}Rs | Date : {self.date} | Source : {self.source} | Description : {self.description}"

class Expense(Transaction):
    def __init__(self, type, amount, date, description, category):
        super().__init__(type, amount, date, description)
        self.category = category

    def __str__(self):
        return f"Date : {self.date} | {self.amount}Rs spent on {self.category} for {self.description}"

class FinanceTracker:
    def __init__(self):
        self.income_trans = []
        self.expense_trans = []

    def add_details(self, item):
        if item.type == "Income":
            self.income_trans.append(item)
        else:
            self.expense_trans.append(item)

    def total_income(self):
        total = 0
        for transaction in self.income_trans:
            total += transaction.amount

        return total
    
    def total_expense(self):
        total = 0
        for transaction in self.expense_trans:
            total += transaction.amount

        return total

    
    def transaction_history(self):
        print(f"\n+~~~~~ Income History ~~~~~+")
        for history in self.income_trans:
            print(history)

        print(f"\n+~~~~~ Expense History ~~~~~+")
        for history in self.expense_trans:
            print(history)

    def transaction_summary(self):
        print(f"Total No. of Income related Transaction : {len(self.income_trans)}")
        print(f"Total no. Expense related Transaction : {len(self.expense_trans)}")
        print(f"Net Transaction Amount : {self.total_income() - self.total_expense()}Rs")
    
def main():
    f_tracker = FinanceTracker()
    while True:
        purpose = input("Enter the purpose Income/Expense (or done to finish) : ").strip().title()
        if purpose == "Done":
            break
        elif purpose == "Income":
            amount = int(input("Enter the amount : "))
            date = input("Enter the date : ")
            while True:
                match = re.fullmatch(r"(?:0[1-9]|[1-2][0-9]|3[0-1])/(?:0[1-9]|1[0-2])/\d{4}", date)
                if not match:
                    print("Date must be in this format (DD/MM/YYYY).")
                    continue
                else:
                    break
            description = input("Description about this income : ").strip().capitalize()
            source = input("Source (like Salary/Freelance etc.) : ").strip().title()

            income = Income(purpose, amount, date, description, source)

            f_tracker.add_details(income)
            print("Info added succesfully !\n")
            

        elif purpose == "Expense":
            category = input("Enter the category (like food/transport etc.) : ").strip().title()
            date = input("Enter the date : ")
            while True:
                match = re.fullmatch(r"(?:0[1-9]|[1-2][0-9]|3[0-1])/(?:0[1-9]|1[0-2])/\d{4}", date)
                if not match:
                    print("Date must be in this format (DD/MM/YYYY).")
                    continue
                else:
                    break
            amount = int(input("Enter the amount : "))
            description = input("Description about this expense : ").strip().capitalize()

            expense = Expense(purpose, amount, date, description, category)

            f_tracker.add_details(expense)
            print("Info added succesfully !\n")

        else:
            print("Enter the purpose correctly !")

    print(f"\nTotal Income : {f_tracker.total_income()}Rs")
    print(f"Total Expenses : {f_tracker.total_expense()}Rs")

    print("\n+~~~~~ Transaction History ~~~~~+")
    f_tracker.transaction_history()

    print("\n+~~~~~ Summary Report ~~~~~+")
    f_tracker.transaction_summary()


main()
