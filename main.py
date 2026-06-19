import json

with open("students.json", "r") as file:
    data = json.load(file)

name = input("Enter name: ")
age = int(input("Enter age: "))
course = input("Enter course: ")

student = {
    "name": name,
    "age": age,
    "course": course
}

data["students"].append(student)

with open("students.json", "w") as file:
    json.dump(data, file, indent=4)

print("Student added successfully")