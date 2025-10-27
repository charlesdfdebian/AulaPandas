import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import MinMaxScaler

exemplo1 = pd.read_csv('ordf.csv')
print(exemplo1)

data= load_iris()
iris_df = pd.DataFrame(data.data, columns=data.feature_names)
iris_df['encoded_target']=data.target

print(iris_df)

iris_df.iloc[0,0]=None
iris_df.iloc[0,1]=None
iris_df.iloc[0,2]=None
iris_df.iloc[1,0]=None
iris_df.iloc[4,3]=None
iris_df.iloc[149,2]=None
iris_df.iloc[3,3]=-9999999999999999
iris_df.iloc[149,2]="fdfdfddsfsdffvxcv"

print(iris_df)

print("isna")
print(iris_df.isna())

print(iris_df[iris_df.isna().any(axis=1)])

iris_df_rem = iris_df.dropna()
print(iris_df_rem)

iris_df_zero = iris_df.fillna(0)#substituir por zero
print(iris_df_zero)
iris_df.info()

#identicação de dados corrompidos
print(iris_df['petal length (cm)'].unique())

#lidando com dados corrompidos
iris_df = iris_df[ iris_df['petal length (cm)']!= 'fdfdfddsfsdffvxcv'].reset_index(drop=True)
print(iris_df)

#identicação pontos fora curva
print(iris_df['petal width (cm)'].unique())

#removendo pontos fora curva
iris_df = iris_df[ iris_df['petal width (cm)']!= -1.0e+16]
print(iris_df)

iris_df['artificial']=np.random.uniform(100,1000,iris_df.shape[0]).round(2)
print(iris_df)

scaler = MinMaxScaler()
print(scaler.fit(iris_df))
novo_iris_df = scaler.transform(iris_df)

novo_iris_df = pd.DataFrame(novo_iris_df, columns=iris_df.columns).round(2)
print(novo_iris_df)

print(novo_iris_df['encoded_target'].unique())
print(novo_iris_df['petal width (cm)'].unique())
print(novo_iris_df['artificial'].unique())
