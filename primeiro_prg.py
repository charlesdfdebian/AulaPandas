import pandas as pd


dataset = [
    [0,0,0],
    [0,1,1],
    [1,0,1],
    [1,1,1]
]
columns = ["a","b","a_or_b"]
ordf= pd.DataFrame(dataset,columns=columns)
#print(ordf)
    
ordf.to_csv('./ordf.csv')
lendo_o_ativo_de_dados = pd.read_csv('./ordf.csv')

print(lendo_o_ativo_de_dados)
print(lendo_o_ativo_de_dados.values)
print(lendo_o_ativo_de_dados.columns)