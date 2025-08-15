###importing libraries
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier  
import pickle

### load daata
df=pd.read_excel('dataset_shops.xlsx')

print(df.columns)

#### pre-processing
df.isnull().sum()
df.dropna()

#### Extract features
x=df.iloc[:,0:2] #### 1,2
print(x)

###extract target variable
y=df.iloc[:,2]
print(y)

####load knn model
model=KNeighborsClassifier(n_neighbors=5)

###train model
model.fit(x,y)

## Model name
filename = 'knn_model.sav'

## Save the model
pickle.dump(model, open(filename, 'wb'))




