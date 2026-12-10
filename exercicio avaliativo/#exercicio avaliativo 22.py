#exercicio avaliativo 22
n1 = float(input("Digite o um numero: "))
n2 = float(input("Digite o outro numero: "))
simbolo = str(input("Digite o simbolo (+, -, *, /): "))

if simbolo == "+":
    print(n1 + n2)
elif simbolo == "-":
    print(n1 - n2)
elif simbolo == "*":
    print(n1 * n2)
elif simbolo == "/":
    print(n1 / n2)
else:
    print("Erro")