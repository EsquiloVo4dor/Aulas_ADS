print("CAIXA ELETRONICO")
print("1 - Consultar saldo")
print("2 - Depositar")
print("3 - Sacar")
print("4 - Sair")

saldoAtual = 2000
opcao = 0
while opcao != 4:
    
    opcao = int(input("Escolha uma opcao (1,2,3,4): "))

    if opcao == 1:
        print("Seu saldo é: ", saldoAtual)
    elif opcao == 2:
        deposito = float(input("Digite o valor do seu depósito: "))
        if deposito > 0:
            print("Depósito realizado com sucesso")
            print("Saldo atual: ",saldoAtual + deposito)
            saldoAtual += deposito
    elif opcao == 3:
        saque = float(input("Digite o valor de saque: "))
        if saque > 0 and saldoAtual >= saque:
            print("Saque realizado com sucesso")
            print("Saldo atual: ",saldoAtual - saque)
    elif opcao == 4:
        print("Encerrando programa...")
        
