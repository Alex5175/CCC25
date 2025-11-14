import math
FILE = "level4_2_large"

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

paces = [0,5,4,3,2,1]

def calculateSteps(distance,limit):
  speed_pos = 0
  sequence = []
  sequence.append(0)
  distance = int(distance)
  limit = int(limit)

  distance_halfed = math.ceil(abs(distance)/2)
  
  even = distance%2==0
  pos = distance>0
  
  for i in range(distance_halfed):
      if speed_pos!=5:
          speed_pos+=1
      sequence.append(paces[speed_pos] if pos else paces[speed_pos]*-1)
  if even:
      sequence+=(sequence[::-1]) 
  else:
      sequence +=(sequence[::-1][1:])

  return sequence


for l in lines:
  seq_str = ""
  
  if len(l.split(" ")) == 1:
      continue

  [distanceXY, limit] = l.split(" ")
  
  [distanceX, distanceY] = distanceXY.split(",")
  print(distanceX, distanceY)

  seqX = calculateSteps(int(distanceX),limit)
  seqY = calculateSteps(int(distanceY),limit)


  seq_str_x = ""
  seq_str_y = ""
    

        
  for x in seqX:
    seq_str_x+= str(x) + " "
    
  for y in seqY:
    seq_str_y+= str(y) + " "
    

  print("X:" + seq_str_x + "\n", end="")
  print("Y:" + seq_str_y + "\n\n", end="")
	
  
  writeLines(FILE_OUT, seq_str_x + "\n")   
  writeLines(FILE_OUT, seq_str_y + "\n\n")   

    
  
    
  
  
  # ´´writeLines(FILE_OUT, str(dist) + " " + str(time) + "\n")


