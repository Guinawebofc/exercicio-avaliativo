#exercicio avaliativo 20
idade = int(input("digite sua idade: "))
if idade >= 60:
    print("voce é idoso")
elif idade >= 18 :
    print("voce é adulto")
elif idade >= 13 :
    print("voce é adolecente")
elif idade >= 0 :
    print("voce é criança")
else:
    print ("voce não nasceu")