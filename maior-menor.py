#Peça dois números e mostre qual é o maior (ou se são iguais).

num1 = int(input("Informe o primeiro número: "))
num2 = int(input("Informe o segundo número: "))

if num1 > num2:
    print(f"O número {num1} é maior que o {num2}")
else:
    print(f"O número {num1} é menor que o {num2}")