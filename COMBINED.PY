from abc import ABC, abstractmethod

# 1. Parent Class
class Person:

    college = "IMCC Pune"  # Class Variable

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.__marks = 0  # Private Variable

    # 2. Getter
    def get_marks(self):
        return self.__marks

    # 3. Setter
    def set_marks(self, marks):
        self.__marks = marks

    # 4. Instance Method
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("College:", Person.college)
        print("Marks:", self.__marks)

    # 5. Class Method
    @classmethod
    def show_college(cls):
        print("College:", cls.college)

    # 6. Static Method
    @staticmethod
    def message():
        print("Welcome to OOPS in Python")


# 7. Single Inheritance
class Student(Person):

    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    # 8. Method Overriding
    def display(self):
        super().display()
        print("Course:", self.course)


# 9. Another Parent Class
class Activity:

    def show_activity(self):
        print("Student participates in activities")


# 10. Multiple Inheritance
class Result(Student, Activity):

    def __init__(self, name, age, course):
        super().__init__(name, age, course)

    def show_result(self):
        print("Student Result")


# 11. Abstraction
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):

    def area(self):
        print("Area of Circle:", 3.14 * 5 * 5)


# Main Program
s1 = Result("Anuja", 20, "MCA")

print(" STUDENT DETAILS ")
s1.display()

print("\n INHERITANCE ")
s1.show_activity()

print("\n ENCAPSULATION ")
s1.set_marks(90)
print("Updated Marks:", s1.get_marks())

print("\n CLASS METHOD ")
Person.show_college()

print("\n STATIC METHOD ")
Person.message()

print("\n POLYMORPHISM / OVERRIDING ")
s1.display()

print("\n ABSTRACTION ")
c = Circle()
c.area()

print("\n RESULT ")
s1.show_result()
