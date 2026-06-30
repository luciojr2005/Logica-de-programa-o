saldo = 0
extrato = []

while True:
    print("\n====== SISTEMA BANCÁRIO ======")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Consultar saldo")
    print("4 - Ver extrato")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    # Depositar
    if opcao == "1":
        valor = float(input("Digite o valor do depósito: R$ "))

        if valor > 0:
            saldo += valor
            extrato.append(f"Depósito: R$ {valor:.2f}")
            print("Depósito realizado com sucesso!")
        else:
            print("Valor inválido!")

    # Sacar
    elif opcao == "2":
        valor = float(input("Digite o valor do saque: R$ "))

        if valor <= saldo and valor > 0:
            saldo -= valor
            extrato.append(f"Saque: R$ {valor:.2f}")
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente ou valor inválido!")

    # Consultar saldo
    elif opcao == "3":
        print(f"Saldo atual: R$ {saldo:.2f}")

    # Ver extrato
    elif opcao == "4":
        print("\n===== EXTRATO =====")

        if len(extrato) == 0:
            print("Nenhuma movimentação realizada.")
        else:
            for movimentacao in extrato:
                print(movimentacao)

        print(f"\nSaldo atual: R$ {saldo:.2f}")

    # Sair
    elif opcao == "5":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!")