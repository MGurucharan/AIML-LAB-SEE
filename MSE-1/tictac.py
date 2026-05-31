import os

win=False
spaces=9
turn='X'

def clear_console():
  if(os.name=='nt'):
    os.system('cls')
  else:
    os.system('clear')

def draw(board):
  for i in range(0,7,3):
    print("  "+board[i]+"|"+board[i+1]+"  |"+board[i+2]+" ")
    if(i<6):
      print("---|---|---")
    
def take_in(board,spaces,turn):
  pos=-1
  print(turn+"'s turn ! \n")
  
  while(pos==-1):
    print("Enter the pos 1-9 \n")
    try:
      pos=int(input())
      if(pos<1 or pos>9 or board[pos-1]!=" "):
        print("Invalid pos ! Try again !\n")
        pos=-1
    except:
      print("Enter valid position !\n")
  
  board[pos-1]=turn
  spaces-=1
  if(turn=='X'):
    turn='O'
  else:
    turn='X'
    
  return board,spaces,turn

def winner(board):
  for i in range(0,7,3):
    if(board[i]==board[i+1]==board[i+2]!=" "):
      return board[i]
  
  for i in range(3):
    if(board[i]==board[i+3]==board[i+6]!=" "):
      return board[i]

  if(board[2]==board[4]==board[6]!=" "):
    return board[2]
  
  if(board[0]==board[4]==board[8]!=" "):
    return board[8]
  
  return None

board=[" "]*9
while not win and spaces:
  clear_console()
  draw(board)
  board,spaces,turn=take_in(board,spaces,turn)
  win=winner(board)
  
print("Final state of the board : \n")
draw(board) 

print("Game ended in a .... \n")
if(win):
  print(f"{win} wins the game !\n")
else:
  print("Draw !")
  
  
  