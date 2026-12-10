#exercicio avaliativo 32
senha = input("digite sua senha: ")

if len(senha) >= 6:
    if "0" in senha or "1" in senha or "2" in senha or "3" in senha or "4" in senha or "5" in senha or "6" in senha or "7" in senha or "8" in senha or "9" in senha:
        print("senha valida")
    else:
        print("senha invalida")
else:
    print("senha invalida")