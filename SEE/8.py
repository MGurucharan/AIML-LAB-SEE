import numpy as np

x=np.array([[0,0],[0,1],[1,0],[1,1]])
y=np.array([0,0,0,1])

weights=np.array([0,0],dtype=float)
iterations=0
max_iterations=100
bias=0.0
learning_rate=0.1


def perceptron(x,y,weights,max_iterations,bias,learning_rate):
  global iterations
  while(iterations<max_iterations):
    e_t=0
    for i in range(len(x)):
      activation=np.dot(x[i],weights)+bias
      output=1 if activation>=0 else 0
      
      if(e_t!=output):
        e_t+=1
        weights+=learning_rate*(y[i]-output)*x[i]
        bias+=learning_rate*(y[i]-output)
    iterations+=1
    if(e_t==0):
      break
  return weights,bias,iterations

weights,bias,iterations=perceptron(x,y,weights,max_iterations,bias,learning_rate)
print(f"Final weights : \n",weights)
print(f"Final bias : \n",bias)
print(f"iterations : \n",iterations)

def test_perceptron(x,weights,bias):
  predictions=[]
  for i in range(len(x)):
      activation=np.dot(x[i],weights)+bias
      output=1 if activation>=0 else 0
      predictions.append(output)
  return predictions

predictions=test_perceptron(x,weights,bias)
print(predictions)