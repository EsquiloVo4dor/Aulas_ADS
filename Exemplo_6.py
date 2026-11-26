aluno = str (input("Digite o nome do aluno: "))
prova = float (input("Digite a nota da prova: "))
trabalho = float (input("Digite a nota do trabalho: "))
atividades = float (input("Digita a nota das atividades: "))

nota_total = prova + trabalho + atividades
media = nota_total /3
print("Aluno:",aluno,"Nota total: ",nota_total,"Média final: ", media)

if media >= 7:
    print("O",aluno,"está aprovado")
else:
    print("O",aluno,"está em exame")

print("A sua média foi: ",media)