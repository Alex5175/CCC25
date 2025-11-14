
FILE = "level2_2_large"

FILE_IN = FILE +".in"
FILE_OUT = FILE +".out"

# Gets all Lines in an File and removes Line Break Character
def readLines(path): 
  with open(path, "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
      lines[i] = lines[i].removesuffix("\n")

  return lines

# Appends specified Line to File
def writeLines(path,line): 
  with open(path, "a") as f:
    f.write(line)

lines = readLines(FILE_IN)

for l in lines:

  dist = 0
  time = 0
  if len(l.split(" ")) == 1:
    continue

  arr = l.split(" ")

  for item in arr:
    if int(item) == 0:
      time += 1
      continue

    time += abs( int(item))
    if int(item) < 0:
      dist -= 1
    else:
      dist +=1
  
  writeLines(FILE_OUT, str(dist) + " " + str(time) + "\n")


