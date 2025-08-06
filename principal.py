#Leandro Baldan
#Murilo Fabri
#Pedro Covre

from dados import palavrass
from sorteio import Sorteio
from partida import Partida
while True:
    tentativa_atual = 1
    #Monta o layout do teclado separando por linhas
    teclado1 = 'QWERTYUIOP'
    teclado2 = 'ASDFGHJKL'
    teclado3 = 'ZXCVBNM'
    letras_na_palavra = []
    #Permite que o usuário selecione o número de letras da palavra secreta
    while True:
        try:
            op = int(input("Escolha a quantidade de letras (3 a 15) ou digite zero para o programa escolher: "))
            while (op !=0) and (op<3 or op>15):
                print('De a 3 a 15')
                op = int(input("Escolha a quantidade de letras (3 a 15) ou digite zero para o programa escolher: "))
            break
        except:
            print('Error')
    partida = Partida()
    palavra_secreta=Sorteio(op)
    palavra_secreta=palavra_secreta.sorteio()
    
    
    print()
    print(f'Quantidade de letras = {len(palavra_secreta)}') #---> imprime quantidade de letras da palavra secreta
    print()
    #Mostra ao usuário quantas tentativas foram gastas
    print(f'tentativa {tentativa_atual}/6')
    #Verifica se a palavra inserida possui a quantidade correta de letras 
    tentativa = input("Tentativa: ")
    while len(tentativa) != len(palavra_secreta):
        print('Tentativa não tem a quantidade de letras da Palavra secreta')
        tentativa = input("Tentativa: ")
        
    partida.jogada(tentativa)
    
    
    while not(tentativa.lower()==palavra_secreta.lower()):
        
        
        if tentativa_atual==7:
            break
        print()
        for i in range(len(palavra_secreta)):
             #Verifica se o usuário acertou a letra na posição certa    
            if (tentativa[i].lower() == palavra_secreta[i].lower()):
                letras_na_palavra.append(tentativa[i].upper())
                l=tentativa[i].upper()
                print(f'\033[1m{l}\033[0m',end=' ')
            
            #Verifica se o usuário não acertou a letra
            elif tentativa[i].lower() not in palavra_secreta.lower():
                l=tentativa[i]
                print(f'{l}',end=' ')
            #Verifica se o usuário acertou a letra na posição errada
            elif tentativa[i].lower() in palavra_secreta.lower():
                letras_na_palavra.append(tentativa[i].upper())
                l=tentativa[i]
                print(f'\033[1m{l}\033[0m',end=' ')
        print()
        print()
        
        #Verifica se as letras do teclado fazem parte da palavra secreta e o imprime com seu respectivo layout
        for i in teclado1:
            if i in letras_na_palavra:
                print(f'\033[1m{i}\033[0m', end=' ')
            else:
                print(f'{i:2}', end=' ')
        print()
        print(' ',end='')
        for i in teclado2:
            if i in letras_na_palavra:
                print(f'\033[1m{i}\033[0m', end=' ')
            else:
                print(f'{i:2}', end=' ')
        print()
        print('    ',end='')
        for i in teclado3:
            if i in letras_na_palavra:
                print(f'\033[1m{i}\033[0m', end=' ')
            else:
                print(f'{i:2}', end=' ')
        print()
        
        #atualiza o número de tentativas
        tentativa_atual=tentativa_atual+1
        
        #Mostra ao usuário quantas tentativas foram gastas
        print(f'tentativa {tentativa_atual}/6')
        
        
        tentativa = input("Tentativa: ")
        #Verifica se a palavra inserida pelo usuário contém a quantidade certa de letras
        while len(tentativa) != len(palavra_secreta):
            print('Tentativa não tem a quantidade de letras da Palavra secreta')
            tentativa = input("Tentativa: ")
            
        #guarda a tentiva
        partida.jogada(tentativa)
        
        
    #Determina se o usuário perdeu ou ganhou baseado no numero de tentativas utilizadas
    if tentativa_atual==7:
        print('PERDEU')
    else:
        print('GANHOU')
    #pergunta se o usuário deseja continuar jogando    
    continuar=input('deseja continuar jogando? [s/n]: ')
    while continuar.lower() not in ('sn'):
        print('Sim ou Não')
        continuar=input('deseja continuar jogando? [s/n]: ')
    #Encerra o programa caso o usuário opte por não continuar jogando
    if continuar.lower() == 'n':
        break
    else:
        pass