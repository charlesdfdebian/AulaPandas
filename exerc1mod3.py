import pandas as pd

json_array = [{'a': 1, 'b': 2}, {'a': 3, 'b': 4}, {'a': 5, 'b': 6}]
df = pd.DataFrame(json_array)
df.info()
# df.describe() – note que pode ser necessário usar print para exibir no console

df = pd.DataFrame([[1, 2], [4, 5], [7, 8]],
       index=['cobra', 'viper', 'sidewinder'],
       columns=['max_speed', 'shield'])
print(df.loc['viper'])
print(df.loc[['viper', 'sidewinder']])

#Exemplo com query:
print("Exemplo com query:")
df = pd.DataFrame({ 'A': range(1, 6),
                    'B': range(10, 0, -2),
                    'C': range(10, 5, -1)})
print("A > B",df.query('A > B'))
print("B == C",df.query('B == C'))
print("df.A > df.B",df[df.A > df.B])

print("Exemplo com merge:")

s1 = pd.Series(['a', 'b'])
s2 = pd.Series(['c', 'd'])
print(pd.concat([s1, s2], axis=1))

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
#print(df.isna())

#Usar merge() com a coluna key
df_sem_nan = pd.merge(df, other, on='key', how='inner')
print(df_sem_nan)

#Se quiser continuar usando .join()
df_joined = df.set_index('key').join(other.set_index('key'), how='inner')
print(df_joined.reset_index())

