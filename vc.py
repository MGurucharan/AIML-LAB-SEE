import random

def display(rooms):
  for row in rooms:
    print(row)
  print()
  
def is_clean(rooms):
  for row in rooms:
    if 1 in row:
      return False
  return True

def move_vac(x,y,n):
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

def calc_per(d,t):
  return 100-((d/t)*100)

n=int(input("Enter the grid size : \n"))

rooms=[[random.choice([0,1]) for _ in range(n)] for _ in range(n)]

x,y=random.randint(0,n-1),random.randint(0,n-1)

print(f"Starting the vacuum cleaner at pos : {x},{y}\n")

print("Initial room state : \n")

display(rooms)

rounds=0
total_r=n*n

while not is_clean(rooms):
  
  rounds+=1
  d_r=0
  
  if(rooms[x][y]==1):
    print(f"Room is dirty cleaning the room at pos : {x},{y}\n")
    rooms[x][y]=0
  else:
    print(f"Room already cleaned at pos : {x},{y}\n")
  
  for row in rooms:
    d_r+=row.count(1)
  
  
  perf=calc_per(d_r,total_r)
  
  print(f"Total performance after {rounds} is {perf:.2f}% \n")

  x,y=move_vac(x,y,n)
  
  print(f"Grid state after {rounds} rounds : \n")
  
  display(rooms)
  
print(f"Ending the simulation! Total rounds : {rounds}")
print("Final grid state : \n")

display(rooms)
    