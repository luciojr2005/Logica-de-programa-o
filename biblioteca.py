livros = []

while True:
    print("\n====== SISTEMA DE BIBLOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Remover livro")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Digite o titulo do livro: ").strip()

        if titulo:
            livros.append(titulo)
            print("Livro cadastrado com sucesso!")
        else:
            print("Titulo inválido!")    

    elif opcao == "2":
        if not livros:
            print("Nenhum livro cadastrado.")        
        else:
          print("\n===== LIVROS CADASTRADOS =====")
          for i, livro in enumerate(livros, start=1):
            print(f"{i}, {livro}")   

    elif opcao == "3": 
       busca = input("DIgite o titulo do livro: ").strip()

       if busca in livros:
           print("Livro encontrado!")

    elif opcao == "4":
        remover = input("Digite o titulo do livro para remover: ").strip()    

        if remover in livros:
            livros.remove(remover)
            print("livro removido com sucesso!")
        else:
            print("Livro não encontrado.")  

    elif opcao == "5":
        print("Sistema encerrado.")
        break 

    else:
        print('Opção inválida!')                