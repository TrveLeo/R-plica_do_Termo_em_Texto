#Leandro Baldan
#Murilo Fabri
#Pedro Covre

from pathlib import Path
import random as rand
from dados import palavrass
Pal_usadas = {}
atual = Path.cwd()
partidas = atual / 'Partidas'
arq_sorteio = partidas / 'sorteio.txt'
class Sorteio:
    chaves = {}
        #Inicializa o objeto com qnt de letras = 0 
    def __init__(self, qnt_letra=0):
        self.letras = qnt_letra
        Sorteio.ler(self)
        
        #Lê as Sorteio.chaves das palavras usadas
    def ler(self):
        if partidas.exists():
            pass
        else:
            partidas.mkdir()
            arq_sorteio = partidas / 'sorteio.txt'
            with open(arq_sorteio,'r') as sort:
                for l in sort:
                    l = l.strip().split(',')
                    if not(l == ['']):#Impede de ler as linhas vazias
                        try:#Se for a primeira vez que sorteio.chaves[l[0]] ele só recebe L[1] e depois adiciona outros l[1]'s
                            Sorteio.chaves[l[0]] += [l[1]]
                        except:
                            Sorteio.chaves[l[0]] = [l[1]]
            
            
        
        #Sorteia a palavra e guarda a chave
    def sorteio(self):
        if self.letras==0:
            qnt=rand.randint(3,15)
            self.letras = qnt
        else:
            qnt = self.letras
       
        pos = rand.randint(0,len(palavrass[qnt]))
        try:
            #verifica se a palavra sorteada já foi escolhida
            while pos in Sorteio.chaves[qnt]:
                pos = rand.randint(0,len(palavrass[qnt]))
        except:
            None
            
        chave = [qnt,pos]
        Sorteio.guarda_chave(self,chave)
        return palavrass[qnt][pos]

    
    def guarda_chave(self,chave): #função que guarda a chave
        if not(arq_sorteio.exists()):
            with open(arq_sorteio,'w') as sort:
                sort.write('')
        with open(arq_sorteio,'a') as sort:
            sort.write(f'{str(chave[0])},{str(chave[1])}\n')



