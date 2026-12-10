#exercicio avaliativo 27
usuario = input("Digite seu usuario: ")
senha = int(input("Digite sua senha: "))

if usuario in ("admin", "user"):
    if senha == 1234 :
        print("Acesso permitido")
    else:
        print("Acesso negado")
else:
    print("Acesso negado")