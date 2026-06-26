student_marks = {
    "Krishna":[90,56,78],
    "Arjun":[56,78,65],
    "Mallika": [52, 56, 60]
}

query_name = input("Enter a name: ")
marks = student_marks[query_name]
average = sum(marks) / len(marks)
print(f"{average:.2f}")