# -*- coding: utf-8 -*-
"""
Created on Wed Oct  7 11:30:20 2020

@author: Vaio
"""
# dados https://www.kaggle.com/harlfoxem/housesalesprediction

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
arquivo = pd.read_csv('kc_house_data.csv')

arquivo.head()

# Excluindo features irrelevantes.
# Só faça isso se você souber o que são.

arquivo.drop('id', axis = 1, inplace = True)
arquivo.drop('date', axis = 1, inplace = True)
arquivo.drop('zipcode', axis = 1, inplace = True)
arquivo.drop('lat', axis = 1, inplace = True)
arquivo.drop('long', axis = 1, inplace = True)

# Definindo variaveis preditoras e variável
y = arquivo['price']
x = arquivo.drop('price', axis=1)

# Separando os dados em treino e teste
x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size = 0.3, random_state=10)

# Criando o modelo
modelo = LinearRegression()
modelo.fit(x_treino, y_treino)

resultado = modelo.score(x_teste, y_teste)
print(resultado)
