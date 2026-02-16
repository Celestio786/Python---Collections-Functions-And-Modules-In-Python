#Iterate Over Keys
student = {"name": "Rabbit", "age": 21, "city": "Surat"}
#Iterate Using keys()
for key in student:
    print(key, student[key])
#Iterate Using values()
for value in student.values():
    print(value)
#Iterate Using items()
for key, value in student.items():
    print(key, ":", value)
#Merging two lists into a dictionary using loops or zip().
keys = ["name", "age", "city"]
values = ["Rana", 21, "Surat"]
#Using zip() (Recommended & Simple)
student = dict(zip(keys, values))
print(student)
#Using a Loop
student = {}
for i in range(len(keys)):
    student[keys[i]] = values[i]
print(student)
#Counting occurrences of characters in a string using dictionaries.
text = "python"
#Using a Dictionary and Loop
count = {}
for char in text:
    if char in count:
        count[char] += 1
    else:
        count[char] = 1
print(count)
#Using get() Method (Cleaner)
count = {}
for char in text:
    count[char] = count.get(char, 0) + 1

print(count)





