students = [
    {"name": "Ahmed", "grades": [85, 90, 78]},
    {"name": "Sara", "grades": [95, 98, 92]},
    {"name": "Omar", "grades": [65, 70, 68]},
    {"name": "Nour", "grades": [88, 75, 82]},
    {"name": "Mohamed", "grades": [92, 87, 95]},
    {"name": "Fatma", "grades": [55, 60, 65]}
]

student_name = input("Enter student's name: ").strip()

found = False

for student in students:
    if student["name"].lower() == student_name.lower():  
        found = True
        
        grades = student["grades"]
        average = sum(grades) / len(grades)
        
        print(f"Average grade: {average:.2f}")
        
        if average >= 90:
            print("Excellent!")
        elif average >= 70:
            print("Good job.")
        else:
            print("Needs improvement.")
        
        break  


if not found:
    print("Student not found.")