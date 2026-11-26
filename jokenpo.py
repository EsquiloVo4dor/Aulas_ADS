import random

opcoes = ["pedra", "papel", "tesoura"]
jogadas = 3
while jogadas > 0:
    jogadas -= 1
    jogador = str(input("Faça a sua jogada: "))
    
    if jogador not in opcoes:
        print("Escolha errada tente novamente.")
        continue
    
    pc = random.choice(opcoes)
    
    print("Jogada do pc:", pc)

    if jogador == "pedra" and pc == "tesoura":
        print("Jogador ganhou!")
    elif jogador == "tesoura" and pc == "papel":
        print("Jogador ganhou!")
    elif jogador == "papel" and pc == "pedra":
        print("Jogador ganhou!")
    elif pc == "pedra" and jogador == "tesoura":
        print("Máquina ganhou, burro!")
    elif pc == "tesoura" and jogador == "papel":
        print("Máquina ganhou, burro!")
    elif pc == "papel" and jogador == "pedra":
        print("Máquina ganhou, burro!")
    elif jogador == pc:
        print("Empate -_-")
    else:
        print("Digite novamente")
        
    if jogadas == 0:
    
        novoJogo = str(input("Deseja jogar novamente? (sim/não)"))
            
        if novoJogo == "sim":
            jogadas = 3
        elif novoJogo == "não":
            break
        else:
            print("Digite novamente")
        
# Faça com que o algoritmo execute 3 vezes e só depois pergunte se deseja continuar
