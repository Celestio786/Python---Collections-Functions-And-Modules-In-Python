file = open("wxample.txt", "w")


file.write("Hello, this is a example text file.\n")
file.write("This file is not even 1 byte.\n")
file.write("This file is blah blah blah")


file.close()

print("Data written successfully and file closed.")
