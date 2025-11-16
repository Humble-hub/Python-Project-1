# Create a dictionary to store student records
students = {
    "student1": {
        "name": "Godwin Martins",
        "age": 18,
        "class": "SS3",
        "grade": "A+",
        "email": "martinsgodwin@gmail.com"
    },
    "student2": {
        "name": "Alice Victor",
        "age": 12,
        "class": "JSS3",
        "grade": "B-",
        "email": "alicevictor@gmail.com"
    },
    "student3": {
        "name": "Divine John",
        "age": 16,
        "class": "SS2",
        "grade": "C",
        "email": "johndivine@gmail.com"
    }
}

# Display all student records
for key, record in students.items():
    print(f"{key}: {record}")
