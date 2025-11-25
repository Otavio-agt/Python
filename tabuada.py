# Peça um número e mostre a tabuada dele (de 1 a 10).

print("Tabuada!")
num = int(input("Informe um número: "))

print(f"\nTabuada do número {num}")
for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")