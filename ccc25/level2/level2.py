
FILE = "level2_1_small"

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
    
    
    numsStr = l.split(" ")
    
    dist = 0
    time = 0
    
    if len(l.split(" ")) == 1:
        continue
    
    for num in numsStr:
        num_int = int(num)

    
        
        if num_int == 0:
            time += 1
    
        elif num_int < 0:
            time -= num_int
            dist -=1
            
        else:
            time += num_int
            dist +=1
    writeLines(FILE_OUT, str(dist) + " " + str(time) + "\n"   )

        

            
    