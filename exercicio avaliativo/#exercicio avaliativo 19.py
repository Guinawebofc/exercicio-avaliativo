#exercicio avaliativo 19
valor = float(input("digite o valor: ").replace(",", "."))
if valor <= 100 :
    valor_final = valor
elif valor <= 500 :
    valor_final = valor * 0.9
else :
    valor_final = valor * 0.8
print(valor_final)