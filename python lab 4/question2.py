
import pandas as pd

# Read the number of students
n = int(input("enter the number of students: "))

# Create an empty list
students = []

# Read student records
for i in range(n):
    name, marks, attendance = input("enter student record (name marks attendance): ").split()

    students.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance)
    })

# Create a Pandas DataFrame
df = pd.DataFrame(students)

# Filter eligible students
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# Sort by marks (descending) and name (alphabetically)
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display the result
if len(eligible) == 0:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

# Display total eligible students
print("Total Eligible:", len(eligible))
