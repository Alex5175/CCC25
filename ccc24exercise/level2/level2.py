
DESK_X = 1
DESK_Y = 3

FILE = "./level2_5"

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
  if len(l.split(" ")) != 3:
    continue

  [room_x, room_y, desk_amount] = l.split(" ")

  curr_desk = 0
  for i in range(int(desk_amount)):
    for j in range(int(DESK_X * DESK_Y)):
      writeLines(FILE_OUT, str(i + 1) + " ",)

    if((i+ 1) % (int(room_x) // 3) == 0):
      writeLines(FILE_OUT, "\n")

  writeLines(FILE_OUT, "\n")


