alunos = []

while True:
    print("\n==== CADASTRO ALUNOS ======")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno")
    print("4 - Remover aluno")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do aluno: ").strip()

        if nome:
            alunos.append(nome)
            print("Aluno cadastrado com sucesso!")
        else:
            print("Nome inválido!")

    elif opcao == "2":
        if not alunos:
            print("Nenhum aluno cadastrado.") 
        else:
            print("\nListar de Alunos:") 
            for i, aluno in enumerate(alunos, start=1):
                print(f"{i}. {aluno}")  

    elif opcao == "3":
        nome = input("Digite o nome pra buscar: ").strip()  

        if nome in alunos:
            print(f"{nome} foi encontrado.") 
        else:
            print("Aluno não encontrado.") 

    elif opcao == "4":
        nome = input("Digite o nome do aluno para remover: ").strip() 

        if nome in alunos:
            alunos.remove(nome)
            print("Aluno removido com sucesso!")    
        else:
          print("Aluno não encontrou.") 

    elif opcao == "5":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!")         

