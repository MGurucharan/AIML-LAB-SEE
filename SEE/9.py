import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score
from sklearn.svm import SVC


data=pd.DataFrame({
  'tweet':[
    'I loved this so much!',
    'hate this!',
    'Worst experience',
    'Poor quality',
    'Nice it looks good',
    'Very good ',
    'Dem looks great !'
  ],
  'label':[
    'positive','negative','negative','negative','positive','positive','positive',
  ]
})

x=data['tweet']
y=data['label']

# Convert data to numbers

vector=TfidfVectorizer()
X_vector=vector.fit_transform(x)

# Split data into train,test and split

X_train,X_test,y_train,y_test=train_test_split(X_vector,y,random_state=42,test_size=0.2)

# Train the model

model=SVC(kernel='linear')
model.fit(X_train,y_train)

# Predict 

y_pred=model.predict(X_test)

# Measure the accuracy score

print("THE ACCURACY SCORE IS : ",accuracy_score(y_test,y_pred))
print()

x=vector.transform(["I loved this too !"])
print("Predicted output is : ",model.predict(x))