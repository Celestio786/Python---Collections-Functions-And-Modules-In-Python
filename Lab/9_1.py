#Mymodule.py
def greet(name):
    return f"Hello, {name}!"
pi = 3.14159
# #Importing thr module
import mymodule
print(mymodule.greet("Rana"))
print(mymodule.pi)    
# #Import Specific Functions or Variables
from mymodule import greet
print(greet("Rana"))
