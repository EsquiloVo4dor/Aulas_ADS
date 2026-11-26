print("==========Sistemas de notas==========")
print("1 - Informar nota")
print("2 - Consultar situação do aluno")
print("3 - Sair")

opcao = 0

while opcao != 3:
    
    nota = int(input("Digite a nota do aluno (1 a 10): "))
    opcao = int(input("Escolha uma opcao (1,2,3): "))

    if nota > 10:
        print("Valor inválido")
    else:
        if opcao == 1:
            print("Nota do aluno: ", nota)
            print("Nota registrada com sucesso.")
        elif opcao == 2:
            print("Nota do aluno: ", nota)
            if nota >= 7:
                print ("Situação = Aprovado")
            elif nota >= 3:
                print ("Situação = Recuperação")
            elif nota < 3:
                print ("Situação = Reprovado")   
            else:
                print("Valor inválido")
        elif opcao == 3:
            print ("Encerrando...")
        else:
            print ("Valor inválido")
    
