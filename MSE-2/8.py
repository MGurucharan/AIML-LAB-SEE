import numpy as np

x=np.array([[0,0],[0,1],[1,0],[1,1]])
y=np.array([0,0,0,1])

weights=np.array([0,0],dtype=float)
bias=0.0
learning_rate=0.1
iterations=0
max_iterations=100

def perceptron(x,y,weights,bias,learning_rate,max_iterations):
  global iterations
  while(iterations<max_iterations):
    e_0=0
    for i in range(len(x)):
      activation=np.dot(x[i],weights)+bias
      output=1 if activation>=0 else 0
      
      if output!=y[i]:
        e_0+=1
        weights+=learning_rate*(y[i]-output)*x[i]
        bias+=learning_rate*(y[i]-output)
    iterations+=1
    if(e_0==0):
      break
  return weights,bias,iterations

weights,bias,iterations=perceptron(x,y,weights,bias,learning_rate,max_iterations)
print("Final Weights : ",weights)
print("Final Bias : ",bias)
print("Final Iterations : ",iterations)

def test_perceptron(x,weights,bias):
  predictions=[]
  for i in range(len(x)):
    activation=np.dot(x[i],weights)+bias
    output=1 if activation>=0 else 0
    predictions.append(output)
  return predictions

predictions=test_perceptron(x,weights,bias)
print(predictions)