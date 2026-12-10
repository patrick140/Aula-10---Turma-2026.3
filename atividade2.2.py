#Como utilizar esse codigo para que o pescador possa informar o peso de mais de um peixe
#e o calculo da multa ser sobre a soma desses pesos?
def calcular_multa(peso):
    Valor_multa = (peso - limite) * multa
    return Valor_multa

limite = 100
multa = 4.00
#Criado duas novas variaveis para controle de pesos e quantidade de peixes
pesos = 0
peixes = 0

#Criar laço de repetição while que continuara a rodar ate ter um input do usuario
while True:
    peso = float(input("Digite o peso do peixe em KG (Somente numeros): "))
    #Variavel pesos onde sera feita a soma de todos os pesos digitados
    pesos = pesos + peso
    #variavel peixes onde sera calculado a quantidade de peixes digitados
    peixes = peixes + 1
    #Controlador para parar a função while
    controlador = int(input("Deseja digitar o peso de mais algum peixe? Digite 1 para sim e 0 para não: "))
    if controlador == 0:
        break

print(f"Quantidade de peixes: {peixes}")
print(f"Peso total: {pesos:.2f}")

if pesos > limite:
    print("Limite excedido!")
    print(f"Valor da multa: {calcular_multa(pesos):.2f}")
else:
    print("Tudo certo! Nenhuma multa a pagar.")