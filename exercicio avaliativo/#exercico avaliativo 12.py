#exercico avaliativo 12
nome_do_produto = input("nome do produto: ")
quantidade_do_produto = int(input("quantos desse produto?: "))
preço_do_produto = float(input("preço do produto: ").replace(",", "."))

print(f"""produto: {nome_do_produto}
quantidade do produto: {quantidade_do_produto}
preço do produto: {preço_do_produto}
valor total da compra: {quantidade_do_produto * preço_do_produto}""")