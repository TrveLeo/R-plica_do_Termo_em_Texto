#Leandro Baldan
#Murilo Fabri
#Pedro Covre

from sorteio import Sorteio
from pathlib import Path
class Partida:
    chave_sequencial=0
    tentativas={}
    
    pasta = 'Partidas'
    caminho = Path.cwd()
    novo=caminho/pasta
    arquivo = novo / 'jogadas.txt'
    
    #carrega as informações de partidas anteriores
    if novo.exists():
            pass
    else:
        novo.mkdir()
        arq_sorteio = novo / 'sorteio.txt'
        with open(arquivo,'r') as arq:
            for l in arq:
                l = l.strip().split(',')
                tentativas[l[0]].append(l[1])
                    

    
    #Inicia o objeto da classe partida e incrementa 1 na chave sequencial
    def __init__(self):
        Partida.chave_sequencial = Partida.chave_sequencial + 1
        Partida.tentativas[Partida.chave_sequencial] = []

    
    #Guarda e salva em um arquivo a tentativa e a chave da partida
    def jogada(self, tentativa):
        Partida.tentativas[Partida.chave_sequencial].append(tentativa)

        with open(Partida.arquivo,'w') as arq:
            for i in Partida.tentativas:
                for j in range(len(Partida.tentativas[i])):
                    arq.write(f'{i},{Partida.tentativas[i][j]}\n')

    
