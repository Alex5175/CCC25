import CCCHelperFunctions 

DESK_X = 1
DESK_Y = 3

FILE = "level1_5"

FILE_IN = FILE +".in"
FILE_OUT = FILE +".out"


def readLines(path): 
  with open(path, "r") as f:
    lines = f.readlines()
    for i in range(len(lines)):
      lines[i] = lines[i].removesuffix("\n")


  return lines

def writeLines(path,line): 
  with open(path, "a") as f:
    f.write(line)

def calculateArea(num1, num2):
  return num1 * num2


lines = CCCHelperFunctions.readLines(FILE_IN)

for l in lines:
  if len(l.split(" ")) == 1:
    continue
  
  [part1, part2] = l.split(" ")
 
  area = calculateArea(int(part1), int(part2))

  result = area / (DESK_X * DESK_Y)

  CCCHelperFunctions.writeLines(FILE_OUT,str(int(result)) + "\n")




