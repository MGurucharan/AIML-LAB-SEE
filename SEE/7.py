class MCP:
  def __init__(self,w,t):
    self.w=w
    self.t=t
  
  def act(self,inputs):
    s=sum(a*b for a,b in zip(self.w,inputs))
    return 1 if s>=self.t else 0

def OR(a,b):
  return MCP([1,1],1).act([a,b])

def AND(a,b):
  return MCP([1,1],2).act([a,b])

def NAND(a,b):
  return MCP([-1,-1],-1).act([a,b])

def AND_NOT(a,b):
  return MCP([1,-1],1).act([a,b])

def XOR(a,b):
  oro=OR(a,b)
  nando=NAND(a,b)
  
  return AND(oro,nando)

for i in [0,1]:
  for j in [0,1]:
    print(f"{i,j} => AND : {AND(i,j)} | OR : {OR(i,j)} | AND_NOT : {AND_NOT(i,j)} | NAND : {NAND(i,j)} | XOR : {XOR(i,j)} \n")

