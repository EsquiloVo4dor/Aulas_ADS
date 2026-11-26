print("==========Votação===========")
print("1 - Cebolinha")
print("2 - Gohan")
print("3 - Athena")
print("4 - Encerrar votação")

cebolinha = 0
gohan = 0
athena = 0
voto = 0

while voto != 4:
    voto = int(input("Escolha seu voto (1,2,3,4): "))

    if voto == 1:
        cebolinha += 1
        print("Voto registrado no Cebolinha")
    elif voto == 2:
        gohan += 1
        print("Voto registrado no Gohan")
    elif voto == 3:
        athena += 1
        print("Voto registrado no Athena")
    else:
        print("Voto inválido")
        
print("=========Resultado==========")
print("Canditado Cebolinha:",cebolinha,"votos")
print("Canditado Gohan:",gohan,"votos")
print("Canditado Athena:",athena,"votos")
        
