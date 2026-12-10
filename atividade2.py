#Como utilizar esse codigo para que o pescador possa informar o peso de mais de um peixe
#e o calculo da multa ser sobre a soma desses pesos?
def calcular_multa(peso):
    Valor_multa = (peso - limite) * multa
    return Valor_multa

limite = 100
multa = 4.00

peso = float(input("Digite o peso do peixe em KG (Somente numeros): "))
    

if peso > limite:
    print("Limite excedido!")
    print(f"Valor da multa: {calcular_multa(peso):.2f}")
else:
    print("Tudo certo! Nenhuma multa a pagar.")