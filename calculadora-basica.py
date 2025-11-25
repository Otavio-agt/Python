# Calculadora simples
# Peça dois números ao usuário e mostre:
# A soma
# A subtração
# A multiplicação
# A divisão

num1 = float(input("Informe o primeiro número: "))
num2 = float(input("Informe o segundo número: "))

#Soma
result_soma = num1 + num2

#Subtração
result_sub = num1 - num2

#Multiplicação
result_multi = num1 * num2

#Divisão
result_div = num1 / num2

print(f"O resultado é {result_soma:.2f}")
print(f"O resultado é {result_sub:.2f}")
print(f"O resultado é {result_multi:.2f}")
print(f"O resultado é {result_div:.2f}")