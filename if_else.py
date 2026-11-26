aluno = str(input("Digite o nome do aluno: "))

nota1 = float(input("Digite a nota da prova: "))
nota2 = float(input("Digite a nota do trabalho: "))
nota3 = float(input("Digite a nota do projeto final: "))

media = (nota1 + nota2 + nota3) /3

if media >= 7:
    print("O aluno", aluno, "está aprovado")
elif media <= 3:
    print("O aluno", aluno, "está reprovado")
else:
    print("O aluno", aluno, "está em exame")
    
print("Média =",media)