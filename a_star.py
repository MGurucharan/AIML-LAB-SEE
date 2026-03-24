import heapq

# Reduced map of Romania 
romania_map = { 
'Arad': {'Sibiu': 140}, 
'Sibiu': {'Arad': 140, 'Rimnicu Vilcea': 80, 'Fagaras': 99}, 
'Rimnicu Vilcea': {'Sibiu': 80, 'Pitesti': 97}, 
'Fagaras': {'Sibiu': 99, 'Bucharest': 211}, 
'Pitesti': {'Rimnicu Vilcea': 97, 'Bucharest': 101}, 
'Bucharest': {} 
} 

# Heuristic: Straight-line distance to Bucharest 
heuristic = { 
'Arad': 366, 
'Sibiu': 253, 
'Rimnicu Vilcea': 193, 
'Fagaras': 176, 
'Pitesti': 100, 
'Bucharest': 0
}

def astar(graph,start,goal,heuristic):
  
  open_list=[]
  heapq.heappush(open_list,(0,start))
  
  g_score={city:float('inf') for city in graph}
  g_score[start]=0
  
  while open_list:
    
    f_score,current=heapq.heappop(open_list)
    
    if(current==goal):
      return g_score[current]
    
    for neighbor,distance in graph[current].items():
      
      tentative_g=g_score[current]+distance
      
      if(tentative_g<g_score[neighbor]):
        g_score[neighbor]=tentative_g
        f_score=g_score[neighbor]+heuristic[neighbor]
        heapq.heappush(open_list,(f_score,neighbor))
  return float('inf')

start='Arad'
goal='Bucharest'

dist=astar(romania_map,start,goal,heuristic)

print(f"SD from {start} to {goal} is {dist}")