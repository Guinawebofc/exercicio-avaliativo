#exercicio avaliativo 26
digito = input("Digite um caractere: ")

if digito in "abcdefghijklmnopqrstuvwxyz":
    print("letra")
elif digito in "0123456789":
    print("numero")
else:
    print("outro simbolo")