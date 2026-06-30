contatos = []

while True:
    print("\n====== AGENDA DE CONTATOS ======")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Editar contato")
    print("5 - Remover contato")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ")

    # Adicionar contato
    if opcao == "1":
        nome = input("Nome: ").strip()
        telefone = input("Telefone: ").strip()
        email = input("E-mail: ").strip()

        contato = {
            "nome": nome,
            "telefone": telefone,
            "email": email
        }

        contatos.append(contato)
        print("Contato adicionado com sucesso!")

    # Listar contatos
    elif opcao == "2":
        if not contatos:
            print("Nenhum contato cadastrado.")
        else:
            print("\n====== CONTATOS ======")

            for i, contato in enumerate(contatos, start=1):
                print(f"""
Contato {i}
Nome: {contato['nome']}
Telefone: {contato['telefone']}
E-mail: {contato['email']}
-------------------------
""")

    # Buscar contato
    elif opcao == "3":
        busca = input("Digite o nome do contato: ").strip().lower()

        for contato in contatos:
            if contato["nome"].lower() == busca:
                print("\nContato encontrado!")
                print(f"Nome: {contato['nome']}")
                print(f"Telefone: {contato['telefone']}")
                print(f"E-mail: {contato['email']}")
                break
        else:
            print("Contato não encontrado.")

    # Editar contato
    elif opcao == "4":
        busca = input("Digite o nome do contato: ").strip().lower()

        for contato in contatos:
            if contato["nome"].lower() == busca:
                contato["telefone"] = input("Novo telefone: ")
                contato["email"] = input("Novo e-mail: ")
                print("Contato atualizado com sucesso!")
                break
        else:
            print("Contato não encontrado.")

    # Remover contato
    elif opcao == "5":
        busca = input("Digite o nome do contato para remover: ").strip().lower()

        for contato in contatos:
            if contato["nome"].lower() == busca:
                contatos.remove(contato)
                print("Contato removido com sucesso!")
                break
        else:
            print("Contato não encontrado.")

    # Sair
    elif opcao == "6":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!")
              
