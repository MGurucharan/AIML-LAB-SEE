import math

def mm(depth,ni,ism,sco,h):
  if(depth==h):
    return sco[ni]
  
  if(ism):
    return max(
      mm(depth+1,ni*2,False,sco,h),
      mm(depth+1,ni*2+1,False,sco,h)
    )
  else:
    return min(
      mm(depth+1,ni*2,True,sco,h),
      mm(depth+1,ni*2+1,True,sco,h),
    )
  

scores=[-1,4,2,6,-3,-5,0,7]
height=int(math.log2(len(scores)))

val=mm(0,0,True,scores,height)

print(val)