import math

def minimax(depth,ni,ism,scores,height):
  
  if(depth==height):
    return scores[ni]
  
  if(ism):
    return max(
      minimax(depth+1,ni*2,False,scores,height),
      minimax(depth+1,ni*2+1,False,scores,height)
    )
  else:
    return min(
      minimax(depth+1,ni*2,True,scores,height),
      minimax(depth+1,ni*2+1,True,scores,height)      
    )


scores=[-1,4,2,6,-3,-5,0,7]

height=int(math.log2(len(scores)))

print(minimax(0,0,True,scores,height))