nome = str(input("Nome do colaborador: "))
salarioAtual = float(input("Salário atual: "))
tempoServico = float(input("Tempo de servico: "))

if salarioAtual <= 500:
    print(reajuste = salarioAtual * 0.25)
elif salarioAtual <= 1000:
    print(reajuste = salarioAtual * 0.20)
elif salarioAtual <= 1500:
    print(reajuste = salarioAtual * 0.15)
elif salarioAtual <= 2000:
    print(reajuste = salarioAtual * 0.10)
elif salarioAtual > 2000:
    print("Sem reajuste")
else:
    print("nao sei")

if tempoServico < 1:
    print("Sem bonus")
elif tempoServico < 3:
    print(salarioAtual + 100)
elif tempoServico < 6:
    print(salarioAtual + 200)
elif tempoServico < 10:
    print(salarioAtual + 300)
elif tempoServico > 10:
    print(salarioAtual + 500)
else:
    print("nao sei")