class MCP:
  def __init__(self,weights,threshold):
    self.weights=weights
    self.threshold=threshold
  
  def activate(self,inputs):
    w_s=sum(w*i for w,i in zip(self.weights,inputs))
    return 1 if w_s>=self.threshold else 0

def OR(x1,x2):
  weights=[1,1]
  threshold=1
  neuron=MCP(weights,threshold)
  return neuron.activate([x1,x2])

def AND(x1,x2):
  weights=[1,1]
  threshold=2
  neuron=MCP(weights,threshold)
  return neuron.activate([x1,x2])

def XOR(x1,x2):
  or_n=MCP([1,1],1)
  nand_n=MCP([-2,-2],-1)
  and_n=MCP([1,1],2)
  
  or_op=or_n.activate([x1,x2])
  nand_op=nand_n.activate([x1,x2])
  
  return and_n.activate([or_op,nand_op])

def AND_NOT(x1,x2):
  weights=[1,-1]
  threshold=1
  neuron=MCP(weights,threshold)
  
  return neuron.activate([x1,x2])

print("OR TABLE : \n")

print(f"(0,0) : {OR(0,0)}\n")
print(f"(0,1) : {OR(0,1)}\n")
print(f"(1,0) : {OR(1,0)}\n")
print(f"(1,1) : {OR(1,1)}\n")

print("AND TABLE : \n")

print(f"(0,0) : {AND(0,0)}\n")
print(f"(0,1) : {AND(0,1)}\n")
print(f"(1,0) : {AND(1,0)}\n")
print(f"(1,1) : {AND(1,1)}\n")

print("XOR TABLE : \n")

print(f"(0,0) : {XOR(0,0)}\n")
print(f"(0,1) : {XOR(0,1)}\n")
print(f"(1,0) : {XOR(1,0)}\n")
print(f"(1,1) : {XOR(1,1)}\n")

print("AND NOT TABLE : \n")

print(f"(0,0) : {AND_NOT(0,0)}\n")
print(f"(0,1) : {AND_NOT(0,1)}\n")
print(f"(1,0) : {AND_NOT(1,0)}\n")
print(f"(1,1) : {AND_NOT(1,1)}\n")
  



  
  
    