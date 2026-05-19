senha_correta = "1234"
tentativas_max = 3

for tentativa in range(tentativas_max):
    senha = input("Digite a senha: ")
    
    if senha == senha_correta:
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta!")
else:
    print("Conta bloqueada!")