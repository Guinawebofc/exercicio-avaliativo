#exercicio avaliativo 18
n1 = float(input("digite um numero: ").replace(",", "."))
n2 = float(input("digite outro numero: ").replace(",", "."))
n3 = float(input("digite mais um numero: ").replace(",", "."))

if n1 > n2 and n1 > n3:
    print(f"{n1} é o maior")
if n2 > n1 and n2 > n3:
    print(f"{n2} é o maior")
if n3 > n2 and n3 > n1:
    print(f"{n3} é o maior")
