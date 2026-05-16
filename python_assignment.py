

#open or create a file in write mode
file = open("example.txt", "w")
file.write("Hello, this is a Ahamed from CHennai.\n")
file.close()

#open the file in read mode
file = open("example.txt", "r")
output = file.read()
print("file contents", output)
file.close()
