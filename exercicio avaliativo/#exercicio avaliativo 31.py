#exercicio avaliativo 31
interesse = input("Digite seu interesse (tecnologia, arte ou esportes): ")
nivel = input("Digite seu nível (iniciante ou avançado): ")

if interesse == "tecnologia" and nivel == "iniciante":
    print("Curso de tecnologia básico")
elif interesse == "tecnologia" and nivel == "avançado":
    print("Curso de tecnologia avançado")
elif interesse == "arte" and nivel == "iniciante":
    print("Curso de artes básico")
elif interesse == "arte" and nivel == "avançado":
    print("Curso de artes avançado")
elif interesse == "esportes" and nivel == "iniciante":
    print("Curso de esportes básico")
elif interesse == "esportes" and nivel == "avançado":
    print("Curso de esportes avançado")
else:
    print("Opção inválida")