import os
import json
from datetime import datetime

DATA_FILE = "site_data.json"


# ---------------- LOAD / SAVE ----------------
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {
        "photos": [],
        "reports": [],
        "budgets": [],
        "contractors": []
    }


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


data = load_data()


# ---------------- HELPERS ----------------
def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ---------------- FEATURES ----------------

def upload_photo():
    print("\nUpload Site Photo")
    path = input("Enter image file path: ").strip()

    if not os.path.exists(path):
        print("File not found!")
        return

    data["photos"].append({
        "path": path,
        "uploaded_at": now()
    })

    save_data(data)
    print("Photo recorded successfully!")


def add_report():
    print("\nAdd Progress Report")
    content = input("Enter report: ")

    data["reports"].append({
        "content": content,
        "created_at": now()
    })

    save_data(data)
    print("Report added!")


def add_budget():
    print("\nBudget Entry")
    title = input("Title: ")
    amount = float(input("Amount: "))
    btype = input("Type (income/expense): ").strip().lower()

    if btype not in ["income", "expense"]:
        print("Invalid type!")
        return

    data["budgets"].append({
        "title": title,
        "amount": amount,
        "type": btype,
        "created_at": now()
    })

    save_data(data)
    print("Budget saved!")


def add_contractor():
    print("\nAdd Contractor")
    name = input("Name: ")
    role = input("Role: ")
    phone = input("Phone: ")

    data["contractors"].append({
        "name": name,
        "role": role,
        "phone": phone
    })

    save_data(data)
    print("Contractor added!")


# ---------------- VIEW DASHBOARD ----------------
def view_dashboard():
    clear()
    print("CONSTRUCTION SITE DASHBOARD")
    print("=" * 40)

    income = sum(x["amount"] for x in data["budgets"] if x["type"] == "income")
    expense = sum(x["amount"] for x in data["budgets"] if x["type"] == "expense")
    balance = income - expense

    print(f"\nIncome   : {income}")
    print(f"Expense  : {expense}")
    print(f"Balance  : {balance}")

    print("\nPHOTOS:")
    for p in data["photos"][-5:]:
        print(f"- {p['uploaded_at']} | {p['path']}")

    print("\nREPORTS:")
    for r in data["reports"][-5:]:
        print(f"- {r['created_at']} | {r['content']}")

    print("\nCONTRACTORS:")
    for c in data["contractors"]:
        print(f"- {c['name']} ({c['role']}) | {c['phone']}")

    input("\nPress Enter to continue...")


# ---------------- MAIN MENU ----------------
def menu():
    while True:
        clear()
        print("CONSTRUCTION TRACKING SYSTEM")
        print("=" * 40)
        print("1. View Dashboard")
        print("2. Upload Photo")
        print("3. Add Progress Report")
        print("4. Add Budget Entry")
        print("5. Add Contractor")
        print("6. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            view_dashboard()
        elif choice == "2":
            upload_photo()
            input("\nPress Enter...")
        elif choice == "3":
            add_report()
            input("\nPress Enter...")
        elif choice == "4":
            add_budget()
            input("\nPress Enter...")
        elif choice == "5":
            add_contractor()
            input("\nPress Enter...")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")
            input("Press Enter...")


# ---------------- RUN ----------------
if __name__ == "__main__":
    menu()