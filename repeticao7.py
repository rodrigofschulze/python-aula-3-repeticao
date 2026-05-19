def calcular_fatorial(n):
    if n < 0:
        return "Fatorial não existe para números negativos"
    
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    
    return resultado

print(calcular_fatorial(5)) # 120
