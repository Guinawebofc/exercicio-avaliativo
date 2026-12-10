#exercicio avaliativo 29
placa = input("Digite a placa: ")

if placa[0] in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" and placa[1] in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" and placa[2] in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" :
    if placa[3] in "0123456789" and placa[4] in "0123456789" and placa[5] in "0123456789" and placa[6] in "0123456789":
        print("Placa valida")
    else:
        print("Placa invalida")
else:
    print("Placa invalida")