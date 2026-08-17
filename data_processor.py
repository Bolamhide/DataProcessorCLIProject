import csv

with open("CLIStudent.csv", "r") as file:
    reader = csv.DictReader(file)
    students = list(reader)

def filter_students(students):
    return [student for student in students if int(student["Score"]) >= 70]

filtered_students = filter_students(students)

scores = [int(student["Score"]) for student in students]

average_score = sum(scores) / len(scores)
highest_score = max(scores)
lowest_score = min(scores)

get_score = lambda student: int(student["Score"])
scores = list(map(get_score, students))

with open("filtered_students.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["Name", "Age", "Department", "Score"])
    writer.writeheader()
    writer.writerows(filtered_students)
