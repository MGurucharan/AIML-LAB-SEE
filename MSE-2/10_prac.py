import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data=pd.DataFrame({
  "Income":[14500,78000,8900,8777],
  "Spending Scores":[12,89,9,8]
})

X=data[["Income","Spending Scores"]]

kmeans=KMeans(n_clusters=3,random_state=42)
kmeans.fit(X)

data['Cluster']=kmeans.labels_

print(data)

plt.scatter(X["Income"],X["Spending Scores"],c=kmeans.labels_)
plt.xlabel("Income")
plt.ylabel("Spending Scores")
plt.show()