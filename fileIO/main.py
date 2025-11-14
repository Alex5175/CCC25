
'''
File Open Modes
r - read
r+ - read and write / does not create file
w - write
w+ - read and write / does create file
a - append
a+ - read and append / does create file

jedes davon mit b dabei = in binär
'''


# Reads all lines in a file, prints out line individually
with open("./test.txt", "r") as f:
  for line in f:
    print(line, end='')


  # Instantly returns all lines as an array
with open("./test.txt", "r") as f:
  print(f.readlines())


# get all lines in a file and remove line break character
with open("./level1_1.in", "r") as f:
  lines = f.readlines()
  for i in range(len(lines)):
    lines[i] = lines[i].removesuffix("\n")

  print(lines)



# Append String to File
with open("./test.txt", "a") as f:
  f.write("ABC")