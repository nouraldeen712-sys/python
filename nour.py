class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def introduce(self):
        print(f"Hello, my name is {self.name}")

    def study(self, subject):
        print(f"I am studying {subject}")

    def is_passed(self):
        if self.grade >= 50:
            print("Student passed")
        else:
            print("Student failed")

student1 = Student("Ahmed", 20, 85)
student1.introduce()
student1.study("Physics")
student1.is_passed()

print("-" * 20)

student2 = Student("Sara", 22, 45)
student2.introduce()
student2.study("Math")
student2.is_passed()

print("-" * 20)

student3 = Student("Omar", 19, 70)
student3.introduce()
student3.study("History")
student3.is_passed()