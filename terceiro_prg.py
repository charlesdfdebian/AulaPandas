import pandas as pd
from sklearn.datasets import load_iris

data= load_iris()
iris_df = pd.DataFrame(data.data, columns=data.feature_names)
iris_df['encoded_target']=data.target
iris_df.columns= [c.replace("(cm)","").rstrip().replace(" ","_") for c in iris_df.columns]
print(iris_df)
print(iris_df.columns)

iris_df.info()

print(iris_df.describe())

#projeção
print(iris_df.loc[0])
print(iris_df.describe().loc['mean'])
print(iris_df.iloc[1])
print(iris_df.iloc[1,2])

#deleção
print(iris_df.drop([0]))
print(iris_df.drop(iris_df.query("sepal_length >=4.5").index))

print(iris_df.drop(iris_df.query("sepal_length >=4.5").index).reset_index())

#junção
s1 = pd.Series(['a', 'b'])
s2 = pd.Series(['c', 'd'])
print(pd.concat([s1, s2], axis=1))
print ("")
print(pd.concat([s1, s2], axis=0))
print ("")

#com merge
df1 = pd.DataFrame({'lkey': ['foo', 'bar', 'baz', 'foo'],
                    'value': [1, 2, 3, 5]})
df2 = pd.DataFrame({'rkey': ['foo', 'bar', 'baz', 'foo'],
                    'value': [5, 6, 7, 8]})
print(df1.merge(df2, left_on='lkey', right_on='rkey', suffixes=("left", "_right")))

print("Exemplo com join:")

df = pd.DataFrame({'key': ['K0', 'K1', 'K2', 'K3', 'K4', 'K5'],
                    'A': ['A0', 'A1', 'A2', 'A3', 'A4', 'A5']})
other = pd.DataFrame({'key': ['K0', 'K1', 'K2'],
                       'B': ['B0', 'B1', 'B2']})
print(df.join(other, lsuffix='_caller', rsuffix='_other'))
print(df.join(other, lsuffix='_caller', rsuffix='_other', how='right'))

#agregações

print(iris_df.head())
print(iris_df.groupby(by=['encoded_target']).count())
print ("")
print(iris_df.groupby(by=['encoded_target']).mean())
print ("")
print(iris_df.groupby(by=['encoded_target']).count().reset_index())
print(iris_df * 2)

#apply
target_names = data.target_names
def mapear_especie(x):
    return target_names[x]

iris_df['especie']=iris_df['encoded_target'].apply(lambda x: mapear_especie(x))
print(iris_df)




