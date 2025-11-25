#Peça 5 números ao usuário e mostre a soma total no final.

soma = 0

for i in range(5):
    num = float(input(f"Digite o {i + 1}º numero: "))
    soma += num

print(f"A soma total dos números é {soma}")