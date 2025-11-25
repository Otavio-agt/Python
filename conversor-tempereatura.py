#Peça a temperatura em Celsius e mostre em Fahrenheit.
#Fórmula: F = (C × 9/5) + 32

celsius = float(input("Informe a temperatura(Celsius): "))

fahrenheit = (celsius * 9/5) + 35

print(f"{celsius} C° equivale a {fahrenheit:.2f} °F")