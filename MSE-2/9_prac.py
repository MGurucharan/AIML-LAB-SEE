import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

data=pd.DataFrame({
  'tweet':[
    'I love this so much',
    'Worst experience',
    'Satisfied with this !',
    'Poor quality !'
  ],
  'label':[
    'positive','negative','positive','negative'
  ]
})


x=data['tweet']
y=data['label']

#Conversion from text->numbers
vector=TfidfVectorizer()
X_vector=vector.fit_transform(x)

#Split-data
X_train,X_test,y_train,y_test=train_test_split(X_vector,y,random_state=42,test_size=0.2)

#Train Model
model=SVC(kernel='linear')
model.fit(X_train,y_train)

#Predict

y_pred=model.predict(X_test)

print("Accuracy score : ",accuracy_score(y_test,y_pred))

#Test on new tweet :

x=vector.transform(["I loved this one !"])
print("Predicted : ",model.predict(x))





