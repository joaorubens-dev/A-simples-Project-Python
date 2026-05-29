opçao = 0
saldo = 0
saldoprincipal = 0

while opçao != 3:


    print("1- Depositar dinheiro")
    print("2- Mostrar Saldo")
    print("3-Sair")

    opçao = int(input("Escolha a opção: "))

    if (opçao == 1):
        deposito = int(input("Valor que vai depósitar: "))
        print ( "Você depósitou: ", deposito)
        saldoprincipal = deposito + saldo

    elif (opçao == 2):
        print( "Seu saldo é:", saldoprincipal)

    elif (opçao == 3):
        print("Saindo...")
        break