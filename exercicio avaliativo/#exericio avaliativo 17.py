#exericio avaliativo 17
n = float(input("digite sua nota de 0 a 10: ").replace(",", "."))
if n <=10:
    if n >= 6:
        print("aprovado")
    elif n >= 0 :
        print("reprovado")
    else:
        print("coloque uma nota valida.")
else:
    print("coloque uma nota valida.")