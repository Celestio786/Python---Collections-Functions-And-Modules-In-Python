my_list = [1,"ab"]

my_list.append(10)
my_list.append(20)
my_list.append(30)
print("List after using append():")

print(my_list)
my_list.insert(1, 15) 
my_list.insert(0, 5) 
print("\nList after using insert():")
print(my_list)

popped_item = my_list.pop(2) 
print("\nList after pop():")
print(my_list)
print("popped item:", popped_item)

my_list.remove(30)
print("\nList after remove():")
print(my_list)


