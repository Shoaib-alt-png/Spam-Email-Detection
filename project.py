import json

with open("students2.json", "r") as file:
    try:
        data = json.load(file)
    except json.JSONDecodeError:
        data = []    

    for i in range(2):
        print("Enter  details of student", i + 1)

        name = input("Enter name:")
        age = int(input("Enter age:"))
        course = input("Enter course:")

        student = {
            "name": name,
            "age" : age,
            "course": course
        }

        data["students"].append(student)

        with open("students2.json", "w") as file:
            json.dump(data, file, indent=4)

        print(" students added successfully")    