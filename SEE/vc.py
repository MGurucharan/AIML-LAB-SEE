import random

def display(rooms):
  for room in rooms:
    print(room)
  print()

def isall_clean(rooms):
  for room in rooms:
    if 1 in room:
      return False
  return True

def next_move(x,y,n):
  moves=['u','d','l','r']
  move=random.choice(moves)
  
  if(move=='u' and x>0):
    x-=1
  elif(move=='d' and x<n-1):
    x+=1
  elif(move=='l' and y>0):
    y-=1
  elif(move=='r' and y<n-1):
    y+=1
  
  return x,y

def calc_perf(dr,tr):
  return 100-((dr/tr)*100)

n=int(input("Enter the total number of rooms : \n"))

rooms=[[random.choice([0,1]) for _ in range(n)] for _ in range(n)]

x,y=random.randint(0,n-1),random.randint(0,n-1)

print("Initial state of the room is : \n")
display(rooms)

print(f"First move is to position : {x},{y} \n")

tr=n*n
rounds=0

while(not isall_clean(rooms)):
  rounds+=1
  dr=0
  
  if(rooms[x][y]==1):
    print(f"Room at position {x},{y} is dirty , cleaning it now !\n")
    rooms[x][y]=0
  else:
    print(f"Room at position {x},{y} is already cleaned !\n")
    
  for room in rooms:
    dr+=room.count(1)
    
  print(f"Displaying current state at round {rounds} of the rooms : \n")
  display(rooms)
  
  print(f"Performance achieved : {calc_perf(dr,tr)}\n")
  
  
  x,y=next_move(x,y,n)
  
  print(f"Moving to next position : {x},{y} \n")


print(f"Final total performance achieved : {calc_perf(dr,tr)} with rounds {rounds}\n")
print(f"Final state of the rooms is : \n")
display(rooms)




    

