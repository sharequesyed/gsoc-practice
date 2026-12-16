#class is a blueprint
#object is the actual home build from the blueprint (i.e. class)


class Student:
    def __init__(self, name, branch, marks):     #these variables in class are called Attributes
        self.name = name
        self.branch = branch
        self.marks = marks

    def calculate_average(self):                #functions in the class are called Methods
            return sum(self.marks) / len(self.marks)

s1 = Student("Shareque", "CSE", [85, 90,57, 92])
s2 = Student("Tareque", "IT", [95, 90, 92])

print(s1.name, "Average:", s1.calculate_average())
print(s2.name, "Average:", s2.calculate_average())

