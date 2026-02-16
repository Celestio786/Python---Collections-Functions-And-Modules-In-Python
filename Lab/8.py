#Function Without Parameters
def greet():
    print("Hello, Rana!")

greet()
#Function With Parameters
def add(a, b):
    return a + b

print(add(5, 3))
#Simple Lambda
square = lambda x: x ** 2
print(square(5))
#Lambda With Multiple Arguments
add = lambda a, b: a + b
print(add(3, 4))

