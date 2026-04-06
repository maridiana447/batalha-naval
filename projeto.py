print("\nQual a dificuldade que você deseja:\n1 - Fácil\n2 - Médio\n3 - Dificil")
dificuldade = int(input("\nQual dificuldade você escolhe: "))
if(dificuldade == 1):
    campo1 = []
    campo2 = []
    for linha in range(0, 4):
        lista = []
        for coluna in range(0,4):
            lista.append(0)
        campo1.append(lista)
    for linha2 in range(0, 4):
        nova = []
        for coluna in range(0,4):
            nova.append(0)
        campo2.append(nova)
    resposta = 9
    jogador = 1
    limite = 3
    while(resposta != 0):
        print(f"\nVez do Jogador {jogador}")
        print("\n1 - Cadastrar o Navio\n2 - Atacar\n3 - Visualizar o Campo\n0 - Sair")
        resposta = int(input("\nDigite sua opção: "))
        if(resposta == 1):
            linha = int(input("\nDigite a linha: "))
            coluna = int(input("\nDigite a coluna: "))
            resposta1 = input("\nBarco maior? (S/N): ").upper()
            if(jogador == 1):
                campo = campo1
            else:
                campo = campo2
            if(resposta1 == 'S'):
                direcao = input("\nDireção (H/V): ").upper()
                if(direcao == 'H'):
                    if(coluna < limite):
                        campo[linha][coluna] = 1
                        campo[linha][coluna+1] = 1
                    else:
                        print("O navio sai do tabuleiro!")
                elif(direcao == 'V'):
                    if(linha < limite):
                        campo[linha][coluna] = 1
                        campo[linha+1][coluna] = 1
                    else:
                        print("O navio sai do tabuleiro!")
            else:
                campo[linha][coluna] = 1
            if(jogador == 1):
                jogador = 2
            else:
                jogador = 1
        elif(resposta == 2):
            linha = int(input("\nDigite a linha: "))
            coluna = int(input("\nDigite a coluna: "))
            if(jogador == 1):
                inimigo = campo2
            else:
                inimigo = campo1
            if(inimigo[linha][coluna] == 1):
                print("Acertou!")
                inimigo[linha][coluna] = 0
                if(coluna < limite and inimigo[linha][coluna+1] == 1):
                    inimigo[linha][coluna+1] = 0
                if(coluna > 0 and inimigo[linha][coluna-1] == 1):
                    inimigo[linha][coluna-1] = 0
                if(linha < limite and inimigo[linha+1][coluna] == 1):
                    inimigo[linha+1][coluna] = 0
                if(linha > 0 and inimigo[linha-1][coluna] == 1):
                    inimigo[linha-1][coluna] = 0
            else:
                print("Errou!")
            ganhou = True
            for l in inimigo:
                if 1 in l:
                    ganhou = False
            if(ganhou == True):
                print(f"\nJogador {jogador} venceu!")
                reset = int(input("\n1 - Jogar novamente\n0 - Sair\n"))
                if(reset == 1):
                    for i in range(4):
                        for j in range(4):
                            campo1[i][j] = 0
                            campo2[i][j] = 0
                else:
                    resposta = 0
            else:
                if(jogador == 1):
                    jogador = 2
                else:
                    jogador = 1
        elif(resposta == 3):
            if(jogador == 1):
                for linha in range(0,4):
                    print(campo1[linha])
            else:
                for linha in range(0,4):
                    print(campo2[linha])
if(dificuldade == 2):
    campo1 = []
    campo2 = []
    for linha in range(0, 6):
        lista = []
        for coluna in range(0,6):
            lista.append(0)
        campo1.append(lista)
    for linha2 in range(0, 6):
        nova = []
        for coluna in range(0,6):
            nova.append(0)
        campo2.append(nova)
    resposta = 9
    jogador = 1
    limite = 5
    while(resposta != 0):
        print(f"\nVez do Jogador {jogador}")
        print("\n1 - Cadastrar o Navio\n2 - Atacar\n3 - Visualizar o Campo\n0 - Sair")
        resposta = int(input("\nDigite sua opção: "))
        if(resposta == 1):
            linha = int(input("\nDigite a linha: "))
            coluna = int(input("\nDigite a coluna: "))
            resposta1 = input("\nBarco maior? (S/N): ").upper()
            if(jogador == 1):
                campo = campo1
            else:
                campo = campo2
            if(resposta1 == 'S'):
                direcao = input("\nDireção (H/V): ").upper()
                if(direcao == 'H'):
                    if(coluna < limite):
                        campo[linha][coluna] = 1
                        campo[linha][coluna+1] = 1
                    else:
                        print("O navio sai do tabuleiro!")
                elif(direcao == 'V'):
                    if(linha < limite):
                        campo[linha][coluna] = 1
                        campo[linha+1][coluna] = 1
                    else:
                        print("O navio sai do tabuleiro!")
            else:
                campo[linha][coluna] = 1
            if(jogador == 1):
                jogador = 2
            else:
                jogador = 1
        elif(resposta == 2):
            linha = int(input("\nDigite a linha: "))
            coluna = int(input("\nDigite a coluna: "))
            if(jogador == 1):
                inimigo = campo2
            else:
                inimigo = campo1
            if(inimigo[linha][coluna] == 1):
                print("Acertou!")
                inimigo[linha][coluna] = 0
                if(coluna < limite and inimigo[linha][coluna+1] == 1):
                    inimigo[linha][coluna+1] = 0

                if(coluna > 0 and inimigo[linha][coluna-1] == 1):
                    inimigo[linha][coluna-1] = 0

                if(linha < limite and inimigo[linha+1][coluna] == 1):
                    inimigo[linha+1][coluna] = 0

                if(linha > 0 and inimigo[linha-1][coluna] == 1):
                    inimigo[linha-1][coluna] = 0
            else:
                print("Errou!")
            ganhou = True
            for l in inimigo:
                if 1 in l:
                    ganhou = False
            if(ganhou == True):
                print(f"\nJogador {jogador} venceu!")
                reset = int(input("\n1 - Jogar novamente\n0 - Sair\n"))
                if(reset == 1):
                    for i in range(6):
                        for j in range(6):
                            campo1[i][j] = 0
                            campo2[i][j] = 0
                else:
                    resposta = 0
            else:
                if(jogador == 1):
                    jogador = 2
                else:
                    jogador = 1
        elif(resposta == 3):
            if(jogador == 1):
                for linha in range(0,6):
                    print(campo1[linha])
            else:
                for linha in range(0,6):
                    print(campo2[linha])
if(dificuldade == 3):
    campo1 = []
    campo2 = []
    for linha in range(0, 8):
        lista = []
        for coluna in range(0,8):
            lista.append(0)
        campo1.append(lista)
    for linha2 in range(0, 8):
        nova = []
        for coluna in range(0,8):
            nova.append(0)
        campo2.append(nova)
    resposta = 9
    jogador = 1
    limite = 7
    while(resposta != 0):
        print(f"\nVez do Jogador {jogador}")
        print("\n1 - Cadastrar o Navio\n2 - Atacar\n3 - Visualizar o Campo\n0 - Sair")
        resposta = int(input("\nDigite sua opção: "))
        if(resposta == 1):
            linha = int(input("\nDigite a linha: "))
            coluna = int(input("\nDigite a coluna: "))
            resposta1 = input("\nBarco maior? (S/N): ").upper()
            if(jogador == 1):
                campo = campo1
            else:
                campo = campo2
            if(resposta1 == 'S'):
                direcao = input("\nDireção (H/V): ").upper()

                if(direcao == 'H'):
                    if(coluna < limite):
                        campo[linha][coluna] = 1
                        campo[linha][coluna+1] = 1
                    else:
                        print("O navio sai do tabuleiro!")
                elif(direcao == 'V'):
                    if(linha < limite):
                        campo[linha][coluna] = 1
                        campo[linha+1][coluna] = 1
                    else:
                        print("O navio sai do tabuleiro!")
            else:
                campo[linha][coluna] = 1

            if(jogador == 1):
                jogador = 2
            else:
                jogador = 1
        elif(resposta == 2):
            linha = int(input("\nDigite a linha: "))
            coluna = int(input("\nDigite a coluna: "))
            direcao = input("\nDireção (H/V): ").upper()
            if(jogador == 1):
                inimigo = campo2
            else:
                inimigo = campo1
            if(direcao == 'H'):
                if(coluna < limite):
                    if(inimigo[linha][coluna] == 1):
                        print("Acertou!")
                        inimigo[linha][coluna] = 0
                    else:
                        print("Errou!")

                    if(inimigo[linha][coluna+1] == 1):
                        print("Acertou!")
                        inimigo[linha][coluna+1] = 0
                    else:
                        print("Errou!")
                else:
                    print("Ataque inválido!")
            elif(direcao == 'V'):
                if(linha < limite):
                    if(inimigo[linha][coluna] == 1):
                        print("Acertou!")
                        inimigo[linha][coluna] = 0
                    else:
                        print("Errou!")

                    if(inimigo[linha+1][coluna] == 1):
                        print("Acertou!")
                        inimigo[linha+1][coluna] = 0
                    else:
                        print("Errou!")
                else:
                    print("Ataque inválido!")
            ganhou = True
            for l in inimigo:
                if 1 in l:
                    ganhou = False
            if(ganhou == True):
                print(f"\nJogador {jogador} venceu!")
                reset = int(input("\n1 - Jogar novamente\n0 - Sair\n"))
                if(reset == 1):
                    for i in range(8):
                        for j in range(8):
                            campo1[i][j] = 0
                            campo2[i][j] = 0
                else:
                    resposta = 0
            else:
                if(jogador == 1):
                    jogador = 2
                else:
                    jogador = 1
        elif(resposta == 3):
            if(jogador == 1):
                for linha in range(0,8):
                    print(campo1[linha])
            else:
                for linha in range(0,8):
                    print(campo2[linha])