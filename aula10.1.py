#Chamada da função com parametros (valores que virão do codigo principal)
def somar_numeros(num1, num2):
    resultado = num1 + num2
    #Retorno do valor para o codigo principal poder utilizar
    return resultado

#chamada da função passando os valores para os parametros (OBRIGATORIO 
#quando a função possui parametros)
total = somar_numeros(float(input("Digite o primeiro valor: ")), float(input(
    "Digite o segundo valor: ")))

print(f"O valor da soma dos dois valores é: {total}")