
FILE = "level1_2_large"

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
  sum_ = 0

  if len(l.split(" ")) == 1:
    continue

  numsStr = l.split(" ")
  for num in numsStr:

    sum_ = sum_ + int(num)


  writeLines(FILE_OUT,str(sum_) + "\n")