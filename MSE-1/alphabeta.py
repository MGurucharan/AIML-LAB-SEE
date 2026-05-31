INF=float('inf')

def ab(node,depth,al,be,maxis):
  if(depth==0 or is_term(node)):
    return evaluate(node)
  
  if(maxis):
    max_eval=-INF
    for child in get_children(node):
      eval=ab(child,depth-1,al,be,False)
      max_eval=max(max_eval,eval)
      al=max(al,eval)
      
      if(al>=be):
        break
    
    return max_eval
  else:
    min_eval=INF
    for child in get_children(node):
      eval=ab(child,depth-1,al,be,True)
      min_eval=min(min_eval,eval)
      be=min(be,eval)
      
      if(al>=be):
        break
    
    return min_eval
  
def get_children(node):
  return node.get('children',[])

def is_term(node):
  return node.get('terminal',False)

def evaluate(node):
  return node.get('value',0)

if __name__=="__main__":
  tree={
    'children':[
      {
        'children':[
          {
            'children':[{'value':2,'terminal':True},{'value':3,'terminal':True}],
          },
          {
            'children':[{'value':5,'terminal':True},{'value':9,'terminal':True}],
          }
        ]
      },
      {
        'children':[
          {
            'children':[{'value':0,'terminal':True},{'value':1,'terminal':True}],
          },
          {
            'children':[{'value':7,'terminal':True},{'value':5,'terminal':True}],
          }
        ]
      }
    ]
  }
  

al=-INF
be=INF

m_d=3

print(ab(tree,m_d,al,be,True))
  
  