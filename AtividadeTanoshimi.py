cardapio = {"nome": "sushi", "preco": 34.55, "nome2": "camarão", "preco2": 22.55}

print("O nosso cardapio é: ")
print(cardapio["nome"])
print(cardapio["preco"])
print(cardapio["nome2"])
print(cardapio["preco2"])

conta = 0


while True:
    escolha = input("Digite a sua escolha: ")
    if escolha == cardapio["nome"]:
        conta = conta + cardapio["preco"]
    elif escolha == cardapio["nome2"]:
        conta = conta + cardapio["preco2"]
    controle = input("Você quer mais alguma coisa? sim ou não?")
    if not controle == "sim":
        break

print("Conta:")
print(f"Total: {conta:.2f}")