#Leandro Baldan
#Murilo Fabri
#Pedro Covre

from pathlib import Path as path
palavrass={}
for i in range(3,16):
    palavrass[i]=[]
palavras=[]
def limpeza_carrega():
    
    pasta = 'Palavras'
    caminho = path.cwd()
    novo=caminho/pasta
    arquivo = novo / 'palavras_corrigidas.txt'
                
    #Retirar palavras com hífen e criar o arquivo com as palavras corrigidas
    with open('Palavras.txt', 'r') as pal:
        for linha in pal:
            palavra=linha.strip()
            if '-' in palavra:
                pass
            else:
                palavras.append(palavra)
        if novo.exists():
            pass
        else:
            novo.mkdir()
        with open (arquivo, 'w') as file:
            for palavra in palavras:
                file.write(f'{palavra}\n')
                
                  
                  
                #guardas as palavras em arquivos csv de acordo com seu numero de letras
    with open(arquivo, 'r') as pal:
        for i in range(3,16):    
            arqu = 'palavras_' + str(i) + '.csv'
            arqu = novo / arqu
            with open(arqu,'w') as arq:
                arq.write('')
        for linha in pal:
            palavra=linha.strip()
            for i in range(3,16):    
                if len(palavra)==i:
                    arqu = 'palavras_' + str(i) + '.csv'
                    arqu = novo / arqu
                    with open(arqu,'a') as arq:
                        arq.write(f'{palavra}\n')

                
                    
            #guarda as palavras em um dicionario, onde a chave é o numero de letras
    for i in range(3,16):
        newpasta = 'palavras_' + str(i) + '.csv'
        arq = novo / newpasta
        if novo.exists():
            with open(arq,'r') as file:
                palavrass[int(i)]=[]
                for palavra in file:
                    palavra=palavra.strip()
                    palavrass[int(i)].append(palavra)
        else:
            novo.mkdir()
            with open(arq,'r'):
                palavrass[int(i)]=[]
                for palavra in arq:
                    palavra=palavra.strip()
                    palavrass[int(i)].append(palavra)
                    
                     
      
limpeza_carrega()