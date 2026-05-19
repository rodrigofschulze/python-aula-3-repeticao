def fibonacci(n):
    sequencia = [0, 1]

    for _ in range(2, n):
        proximo_termo = sequencia[-1] + sequencia[-2]
        sequencia.append(proximo_termo)
        
    return sequencia[:n]

n_termos = 10
print(fibonacci(n_termos))
