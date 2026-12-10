#exercicio avaliativo 30
cargo = input("Digite seu cargo: ")
ação = input("Digite a ação: ")

if cargo == "admin" and ação in ("ler", "editar", "excluir"):
    print("Ação permitida")
elif cargo == "editor" and ação in ("ler", "editar"):
    print("Ação permitida")
elif cargo == "visitante" and ação == "ler":
    print("Ação permitida")
else:
    print("Ação negada")