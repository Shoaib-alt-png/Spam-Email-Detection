import json

with open ("Expenses.json","r") as file:
    data = json.load(file)

item = input("Enter item:")
amount = float(input("Enter amount:"))

expense = {
    "item" : item,
    "amount": amount
}

data["Expenses"].append(expense)

with open("Expenses.json","w") as file:
    json.dump(data, file, indent=4 )

print("Expenses saved successfully!")
