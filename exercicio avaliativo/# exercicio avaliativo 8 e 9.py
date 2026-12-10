# exercicio avaliativo 8 e 9
n1 = float(input("digite um numero: ").replace(",", "."))
n2 = float(input("digite outro numero: ").replace(",", "."))
print(f"""{n1} + {n2} = {n1 + n2}
{n1} - {n2} = {n1 - n2}
{n1} * {n2} = {n1 * n2}
{n1} / {n2} = {n1 / n2}""")

#exericio avaliativo 9
#obs.: eu coloquei o simbolo de aproximado (≃) e não o simbolo de igual (=) na divisão inteira
print(f"""{n1} / {n2} ≃ {n1 // n2}
{n1} / {n2} = {n1 // n2} com resto {n1 % n2}
{n1} ^ {n2} = {n1 ** n2}""")