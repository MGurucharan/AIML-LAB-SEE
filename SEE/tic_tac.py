import os

turn='X'
spaces=9
win=False

def clear_console():
  if(os.name=='nt'):
    os.system('cls')
  else:
    os.system('clear')


def draw_board(board):
  for i in range(0,7,3):
    print("  "+board[i]+"|"+board[i+1]+"  |"+board[i+2]+" ")
    if(i<6):
      print("---|---|---")
    
def take_in(board,spaces,turn):
  pos=-1
  
  print(f"{turn}'s turn to play : \n")
  
  while(pos==-1):
    try:
      pos=int(input())
      if(pos<1 or pos>9 or board[pos-1]!=" "):
        print("Enter a valid position !\n")
        pos=-1
    except:
      print("Invalid position entered !\n")

  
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
  
  for i in range(0,3):
    if(board[i]==board[i+3]==board[i+6]!=" "):
      return board[i]
    
  if(board[2]==board[4]==board[6]!=" "):
    return board[2]

  if(board[0]==board[4]==board[8]!=" "):
    return board[0]
  
  return None

board=[" "]*9

while not win and spaces:
  clear_console()
  draw_board(board)
  board,spaces,turn=take_in(board,spaces,turn)
  win=winner(board)

print("Game ended ! \n")
print("Who won ?? Games ends : .....\n")


if(win):
  print(f"{win} wins the game !\n")
else:
  print(f"game ended in a draw !\n")  
  
print("Final state of the board \n")
draw_board(board)
  
  
    
