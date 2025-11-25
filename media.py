# Peça três notas e mostre a média.
# Se a média for maior ou igual a 7, mostre “Aprovado”; senão, “Reprovado”.

nota1 = float(input("Informe a primeira nota: "))
nota2 = float(input("Informe a segunda nota: "))
nota3 = float(input("Informe a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print(f"Sua média foi de {media:.2f}")

if media >= 7:
    print("Você foi aprovado!")
else:
    print("Você foi reprovado!")