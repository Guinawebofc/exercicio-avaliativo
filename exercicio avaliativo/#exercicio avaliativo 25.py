#exercicio avaliativo 25
idade = int(input("Digite sua idade: "))
documento = input("tem documento?: ").lower

if idade >= 18:
    if documento == "sim" :
        print("Entrada permitida")
    else:
        print("Entrada negada")
else:
    print("Entrada negada")