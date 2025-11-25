from calculadora import soma  # importa a função soma

n1 = float(input("Informe o primeiro número: "))
n2 = float(input("Informe o segundo número: "))

resultado = soma(n1, n2)
print(f"A soma de {n1} + {n2} é {resultado}")
