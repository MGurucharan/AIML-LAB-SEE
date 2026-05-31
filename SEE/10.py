import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data=pd.DataFrame({
  'Annual_Income': [40000,50000,20000,80000,90000,30000,100000,25000], 
  'Spending_Score': [60,65,30,80,85,40,90,35] 
})

X=data[['Annual_Income','Spending_Score']]

#Kmeans 

kmeans=KMeans(n_clusters=3,random_state=42)
kmeans.fit(X)

data['Clusters']=kmeans.labels_

print(data)

plt.scatter(X['Annual_Income'],X['Spending_Score'],c=kmeans.labels_)
plt.xlabel('Income')
plt.ylabel('Spending Score')
plt.title("Customer Segmentation")
plt.show()
