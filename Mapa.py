from Cidade import Cidade
from Adjacente import Adjacente

class Mapa:
    arad = Cidade("Arad", 0)
    zerind = Cidade("Zerind", 75)
    oracle = Cidade("Oracle", 71)
    timisoara = Cidade("Timisoara", 118)
    sibiu = Cidade("Sibiu", 140)
    lugoj = Cidade("Lugoj", 111)
    mehadia = Cidade("Mehadia", 70)
    debreta = Cidade("Dobreta", 75)
    fagaras = Cidade("Fagaras", 99)
    rimnicuVilcea = Cidade("Rimnicu Vilce", 80)
    craiova = Cidade("Criova", 120)
    pitesti = Cidade("Pitesti", 97)
    bucharest = Cidade("Bucharest", 211)
    
    arad.addCidadeAdjacente(Adjacente(timisoara, 118))  
    arad.addCidadeAdjacente(Adjacente(sibiu, 140))
    arad.addCidadeAdjacente(Adjacente(zerind, 75))
       
    zerind.addCidadeAdjacente(Adjacente(oracle, 71))
    
    oracle.addCidadeAdjacente(Adjacente(sibiu, 151))
    
    timisoara.addCidadeAdjacente(Adjacente(lugoj, 111))
    
    lugoj.addCidadeAdjacente(Adjacente(mehadia, 70))
    
    sibiu.addCidadeAdjacente(Adjacente(fagaras, 99))
    sibiu.addCidadeAdjacente(Adjacente(rimnicuVilcea, 80))
    
    debreta.addCidadeAdjacente(Adjacente(craiova, 120))
    
    rimnicuVilcea.addCidadeAdjacente(Adjacente(craiova, 140))
    rimnicuVilcea.addCidadeAdjacente(Adjacente(pitesti, 97))
    
    fagaras.addCidadeAdjacente(Adjacente(bucharest, 211))
    
    craiova.addCidadeAdjacente(Adjacente(pitesti, 138))
    
    pitesti.addCidadeAdjacente(Adjacente(bucharest, 101))

    
'''mapa = Mapa()
mapa.portoUniao.nome
mapa.portoUniao.visitado
mapa.portoUniao.adjacentes
mapa.portoUniao.distanciaObjetivo
for i in range(len(mapa.portoUniao.adjacentes)):
    print(mapa.portoUniao.adjacentes[i].cidade.nome)'''
