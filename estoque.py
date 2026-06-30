estoque  = []

while True:
    print("\n====== SISTEMA DE ESTOQUE ======")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto")
    print("4 - Atualizar quantidade")
    print("5 - Remover  produto")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
       nome = input("Nome do produto: ").strip()

       try:
           quantidade = int(input("Quantidade: "))

           produto = {
               "nome": nome,
               "quantidade": quantidade
           }

           estoque.append(produto)
           print("Produto cadastrado com sucesso!")

       except ValueError:
           print("Digite uma quantidade válida!")

    elif opcao == "2":
        if not estoque:
            print("Nenhum produto cadastrado.") 
        else:
            print("\n====== PRODUTOS ======") 

            for i, produto in enumerate(estoque, start=1):
                print(
                    f"{i}. {produto['quantidade']}"
                )
    elif opcao == "3":
       busca = input("Digite o nome do produto: ").strip().lower()

       for produto in estoque:
           if produto["nome"].lower() == busca:
               print("\nProduto encontrado!")
               print(f"Nome: {produto['nome']}") 
               print(f"quantidade: {produto['quantidade']}")
               break
    else:
        print("Produto não encontrado")                                     