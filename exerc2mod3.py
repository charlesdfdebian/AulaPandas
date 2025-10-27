import pandas as pd
import numpy as np


#############Groupby e apply##################


#Groupby
df = pd.DataFrame({'Animal': ['Falcon', 'Falcon',
                               'Parrot', 'Parrot'],
                    'Max Speed': [380., 370., 24., 26.]})
grouped = df.groupby(['Animal'])
print(grouped.mean())

#apply
df = pd.DataFrame([[4, 9]] * 3, columns=['A', 'B'])
print("resultado em 3 indices ")
print(df)

df_raiz=df.apply(np.sqrt)
print("raiz quadrada dos dois valores")
print(df_raiz)

df['A'] = df['A'].apply(lambda x: x + 1)#soma A + 1
print("soma A + 1")
print(df)

df['C'] = df.apply(lambda x: x['A']+x['B'], axis=1)#soma A + B
print("somamos A + B, sendo A somado anteriormente")
print(df)