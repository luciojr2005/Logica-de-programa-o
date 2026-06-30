livros = []

while True:
    print("\n====== SISTEMA DE BIBLIOTECA ======")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Remover livro")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    # Cadastrar livro
    if opcao == "1":
        titulo = input("Digite o título do livro: ").strip()
        autor = input("Digite o autor do livro: ").strip()

        if titulo and autor:
            livro = {
                "titulo": titulo,
                "autor": autor
            }

            livros.append(livro)
            print("Livro cadastrado com sucesso!")
        else:
            print("Título ou autor inválido!")

    # Listar livros
    elif opcao == "2":
        if not livros:
            print("Nenhum livro cadastrado.")
        else:
            print("\n====== LIVROS CADASTRADOS ======")

            for i, livro in enumerate(livros, start=1):
                print(f"{i}. Título: {livro['titulo']} | Autor: {livro['autor']}")

    # Buscar livro
    elif opcao == "3":
        busca = input("Digite o título do livro: ").strip().lower()

        encontrado = False

        for livro in livros:
            if livro["titulo"].lower() == busca:
                print("\nLivro encontrado!")
                print(f"Título: {livro['titulo']}")
                print(f"Autor: {livro['autor']}")
                encontrado = True
                break

        if not encontrado:
            print("Livro não encontrado.")

    # Remover livro
    elif opcao == "4":
        busca = input("Digite o título do livro para remover: ").strip().lower()

        encontrado = False

        for livro in livros:
            if livro["titulo"].lower() == busca:
                livros.remove(livro)
                print("Livro removido com sucesso!")
                encontrado = True
                break

        if not encontrado:
            print("Livro não encontrado.")

    # Sair
    elif opcao == "5":
        print("Sistema encerrado.")
        break

    # Opção inválida
    else:
        print("Opção inválida! Tente novamente.")