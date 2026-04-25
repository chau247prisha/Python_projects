class Student:

    class_year=2024
    num_students=0

    def __init__(self, name, age):
        self.name=name
        self.age=age
        Student.num_students+=1 # so here for each object created num_students will increase by 1 and we'll get number of students

student1 = Student("Spongebob", 30)

student2 = Student("Patrick", 32)

student3 = Student("Squidward", 55)

student4 = Student("Sandy", 27)

print(f"My graduating class of {Student.class_year} has {Student.num_students} students")

print(student1.name, end=" ")
print(student1.age)
print(student2.name, end=" ")
print(student2.age)
print(student3.name, end=" ")
print(student3.age)
print(student4.name, end=" ")
print(student4.age)
