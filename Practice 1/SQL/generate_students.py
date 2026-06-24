from faker import Faker
import random
import csv

# 生成中文姓名
fake = Faker("zh_CN")

majors = [
    "Business Analytics",
    "Computer Science",
    "Data Science",
    "Economics",
    "Finance",
    "Marketing",
    "Accounting",
    "Information Systems"
]

genders = ["Male", "Female"]

output_file = "students.csv"
num_students = 100

with open(output_file, mode="w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    writer.writerow([
        "student_no",
        "name",
        "gender",
        "age",
        "height_cm",
        "major",
        "email"
    ])

    for i in range(1, num_students + 1):
        student_no = f"S{i:04d}"
        name = fake.name()
        gender = random.choice(genders)
        age = random.randint(18, 26)
        height_cm = round(random.uniform(155, 190), 1)
        major = random.choice(majors)
        email = fake.email()

        writer.writerow([
            student_no,
            name,
            gender,
            age,
            height_cm,
            major,
            email
        ])

print(f"成功生成 {num_students} 条学生数据，已保存到 {output_file}")