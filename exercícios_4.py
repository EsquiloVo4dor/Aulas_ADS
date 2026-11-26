nivelAcesso = str(input("Digite seu nível de acesso (admin/professor/aluno): "))
senha = int(input("Digite a senha: "))

if nivelAcesso == "admin" and senha == 123:
    print("Acesso total")
elif nivelAcesso == "professor" and senha == 123:
    print("Acesso intermediário")
elif nivelAcesso == "aluno" and senha == 123:
    print("Acesso básico")
else:
    print("Acesso negado")