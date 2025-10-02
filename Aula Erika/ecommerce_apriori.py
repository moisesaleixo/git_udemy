import pandas as pd

dados = pd.read_csv('base_tratamento_ecommerce.csv', encoding='latin-1', sep = ';', header = None)
transacoes = []
tamanho_coluna = len(dados)
linha = dados.values[0]
tamanho_linha = len(linha)

# For para conversão de dataframe -> lista
for i in range(0, tamanho_coluna):
    transacoes.append([str(dados.values[i, j]) for j in range(0, tamanho_linha)])

# importar o método apriori da arquivo apyori
from apyori import apriori

# min_lenght é a quantidade mínima de itens que o algoritmo irá gerar por regra
# não faz sentido regras com apenas um produto
regras = apriori(transacoes, min_support=0.1, min_confidence=0.3, min_lift=2.0, min_lenght=2)

resultados = list(regras)


resultados2 = [list(x) for x in resultados]

resultadoFormatado = []
for j in range(0, 5):
    resultadoFormatado.append([list(x) for x in resultados2[j][2]])
print(resultadoFormatado)
