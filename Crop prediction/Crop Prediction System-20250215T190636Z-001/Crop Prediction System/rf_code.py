####importing libraries
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

###load data
df=pd.read_excel('datas.xlsx')

print(df.head())
print(df.columns)

### pre-processing
df.isnull().sum()
df.dropna()

#### extract features
x=df.iloc[:,0:2]

### Extract target attribute
y=df.iloc[:,2]

print(x.head())
print(y.head())

#### initialize model
model = RandomForestClassifier(random_state=20, n_estimators=100)

###training the modle
model.fit(x,y)

#### name of model
## Model name
filename = 'rf_model.sav'

## Save the model
pickle.dump(model, open(filename, 'wb'))