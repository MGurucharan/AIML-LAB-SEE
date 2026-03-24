import random

def display(rooms):
  for room in rooms:
    print(room)
  print()

def is_all_clean(rooms):
  for room in rooms:
    if 1 in room:
      return False
  return True

def move_vacuum(x,y,n):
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

n=int(input("Enter the rooms size : \n"))

rooms=[[random.choice([0,1]) for _ in range(n)] for _ in range(n)]

x,y=random.randint(0,n-1),random.randint(0,n-1)

print(f"Starting at initial pos : {x},{y} \n")

print(f"Initial state of the rooms : \n")

display(rooms)

tr=n*n
rounds=0

while(not is_all_clean(rooms)):
  
  rounds+=1
  
  dr=0
  
  if(rooms[x][y]==1):
    print(f"Room at pos : {x},{y} is dirty , cleaning it! \n")
    rooms[x][y]=0
  else:
    print(f"Room at pos : {x},{y} already cleaned! \n")
  
  for room in rooms:
    dr+=room.count(1)
    
  
  per=calc_perf(dr,tr)
  
  print(f"Rooms state after round {rounds} : \n")
  
  display(rooms)
  
  print(f"Performance after round {rounds} is {per:.2f}% \n")
  
  x,y=move_vacuum(x,y,n)
  
  print(f"Cleaner's next pos : {x},{y} \n")
  

print(f"Ending Simulation ! Total rounds : {rounds} \n")
print("Final state after cleaning all the rooms : \n")
display(rooms)





  
