###--------------------------------problem statement------------------------------###
###'''Use a ramdom forest clasifier wheather a person is likely to purchase a product based on certain features,
### age gender and estimated salary'''
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
data ={'agr':[25,30,40,45,32,18,25,65,60],
        'gender':['f','f','m','m','f','m','f','m','f'],
        'estimated_salary':[30000,40000,60000,20000,35000,80000,45000,90000,100000],
        'purchased':[1,0,1,1,0,0,1,0,1]}
df= pd.DataFrame(data)
print(df)
label_encoder= LabelEncoder()
df['gender']= label_encoder.fit_transform(df['gender'])
x= df.drop('purchased',axis=1 )
y= df['purchased']
x_train,x_test,y_train,y_test= train_test_split(x,y,test_size=0.2,random_state=42)
random_forest_clasifier=RandomForestClassifier(n_estimators=100,random_state=42)
random_forest_clasifier.fit(x_train,y_train)
y_pred= random_forest_clasifier.predict(x_test)
user_age= float(input('enter your age: '))
user_gender= input('''enter your gender M/F : ''')
estimated_salary= float(input('enter your salary: '))
use_label_encoded=label_encoder.transform([user_gender])[0]
user_data= [[user_age,estimated_salary,use_label_encoded]]
prediction= random_forest_clasifier.predict(user_data)
if prediction[0]==1:
    print('''person want to purchase''')
else:
    print('nahi le ga yrr ')