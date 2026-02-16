x = 100  

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        ab = "Aftab"  

    def show(self):
        ab = "Local Variable"  
        print("Local variable:", ab)
        print("Global variable:", x)

s1 = Student("Aftab", 20)

print("Name:", s1.name)
print("Age:", s1.age)

s1.show()   
