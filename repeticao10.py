for i in range(tentativas):
    print("\n=== MENU ===")
    print("1 - Dizer Olá")
    print("2 - Somar dois números")
    print("3 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        print("Olá! Tudo bem?")
    
    elif opcao == "2":
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        print(f"Soma: {n1 + n2}")
    
    elif opcao == "3":
        print("Saindo do programa...")
        break
    
    else:
        print("Opção inválida!")
else:
    print("Limite de execuções atingido.")