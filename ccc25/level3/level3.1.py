
FILE = "level3_0_example"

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

paces = [-1,-2,-3,-4,-5,0,5,4,3,2,1]


for l in lines:
  
    if len(l.split(" ")) == 1:
        continue

    [distance, limit] = l.split(" ")
    
    sequence = "0 "
    
    step_count = 0
    distance = int(distance)
    limit = int(limit)
    start_pace = 5

    temp_seq = []

    for i in range(distance):
      if i < ((distance // 2) ):
        temp_seq.append(5)

    temp_seq = temp_seq + temp_seq[::-1]

    for x in temp_seq:
      sequence+= str(x) + " "
    sequence += "0"
    print(sequence)
  # writeLines(FILE_OUT, str(dist) + " " + str(time) + "\n")


