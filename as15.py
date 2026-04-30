students = {
    101: "Abhishek",
    102: "Rahul",
    103: "Priya",
    104: "Sneha",
    105: "Kiran"
}
print(students)

#1.1
students[106] = "Ravi"
print(students)

#1.2
students[103] = "Pooja"
print(students)
#1.3
print(students[102])

#1.4
students = {
    101: {"name": "Abhishek", "age": 21},
    102: {"name": "Rahul", "age": 22},
    103: {"name": "Priya", "age": 20}
}

for key, value in students.items():
    print("Student ID:", key)
    for k, v in value.items():
        print(k, ":", v)

#1.6
print(students[101]["name"])
print(students[102]["age"])

#1.7
del students[103]
print(students)