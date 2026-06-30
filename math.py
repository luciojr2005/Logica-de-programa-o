import math

while True:
    print("\n====== CALCULADORA CIENTIFICA =======")
    print("1- Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Potência")
    print("6 - Raiz quadrada")
    print("7 - Seno")
    print("8 - Cosseno")
    print("9 - Tragente")
    print("10 - Logaritmo")
    print("11 - Fatorial")
    print("12 - Sair")

    opcao = input("Escolha uma opção: ")

    try:
        if opcao == "1":
          a = float(input("Primeiro núemro: ")) 
          b = float(input("Segundo número: ")) 
          print(f"Resultado: {a + b}")

        elif opcao == "2": 
           a = float(input("Primeiro número: "))
           b = float(input("Segundo número: "))
           print(f"Resultado: {a - b}")  

        elif opcao == "3":
            a = float(input("Primeiro número: "))
            b = float(input("Segundo número: "))
            print(f"Resultado: {a * b}")

        elif opcao == "4":
           a = float(input("Primeiro número: "))
           b = float(input("Segundo número: "))

           if b == 0:
               print("Não é possivel dividir por zero!") 
           else:
              print(f"Resultado: {a / b}")

        elif opcao == "5": 
           a = float(input("Base: "))  
           a = float(input("Expoente: "))         
           print(f"Resultado: {math.pow(a, b)}") 

        elif opcao == "6":
           a = float(input("Número: "))  

           if a < 0:
               print("Não existe raiz quadrada real de número negativo") 

           else:
                print(f"Resultado: {math.sqrt(a)}")   

        elif opcao == "7":
            angulo = float(input("Ângulo em graus: "))
            radianos = math.radians(angulo)
            print(f"Seno: {math.sin(radianos)}")   

        elif opcao == "8":
            angulo = float(input("Âmgulo em graus: ")) 
            radianos = math.radians(angulo)
            print(f"Cosseno: {math.cos(radianos)}")

        elif opcao == "9":
            angulo = float(input("Ângulo em graus: ")) 
            radianos = math.radians(angulo)
            print(f"Targente: {math.tan(radianos)}") 

        elif opcao == "10":
            a = float(input("Número: "))

            if a <= 0:
                print("O logaritmo sónexiste para números positivos!")
            else:
                print(f"Logaritmo natural: {math.log(a)}")

        elif opcao == "11":
            n = int(input("Digite um número inteiro: "))

            if n < 0:   
                print("Não existe fatorial de núemro negativo!")

            else: print(f"Fatorial: {math.factorial(n)}")

        elif opcao == "12":
            print("Caculadora encerrada.")
            break

        else:
            print("Opção inválida!")
    except ValueError:
        print("Digite valores numéricos válidos!")                                      