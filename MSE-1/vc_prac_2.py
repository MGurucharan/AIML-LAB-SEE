import random

def display(rooms):
  for row in rooms:
    print(row)
  print()


def is_clean(rooms):
  for room in rooms:
    if 1 in room:
      return False
  return True

def move(x,y,n):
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

def calc_perf(d,t):
  return 100-((d/t)*100)

n=int(input("Enter the grid size (nxn) : \n"))

rooms=[[random.choice([0,1]) for _ in range(n)] for _ in range(n)]

x,y=random.randint(0,n-1),random.randint(0,n-1)

print("Initial state of the room : \n")
display(rooms)

print(f"Intitial move is {x},{y}\n")

rounds=0
t_r=n*n

while not is_clean(rooms):
  rounds+=1
  
  d_r=0
  
  if(rooms[x][y]==1):
    print(f"Room is dirty , cleaning the room at pos : {x},{y} \n")
    rooms[x][y]=0
  else:
    print(f"Room at pos : {x},{y} is already cleaned \n")
  
  for room in rooms:
    d_r+=room.count(1)
    
  perf=calc_perf(d_r,t_r)
  
  print(f"State of the rooms after Round {rounds}\n")
  display(rooms)
  
  print(f"Performance after round {rounds} : {perf:.2f}\n")
  
  x,y=move(x,y,n)
  
  print(f"Next moving to pos : {x},{y}\n")


print(f"Ending simulation , Total Rounds : {rounds}\n")
print(f"State of the Rooms in the final round : \n")
display(rooms)  
  
  
  
  







   