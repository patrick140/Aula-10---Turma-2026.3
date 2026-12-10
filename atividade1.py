#declaração da função
def calcular_soma(num1, num2):
    resultado = num1 + num2
    return resultado
    
#criação da lista para salvar as somas
resultados = []
#Repetição FOR para fazer as chamadas da função
for i in range(1, 4):
    #Chamada da função passando seus parametros(valores)
    resultado = calcular_soma(int(input(f"digite o primeiro valor do {i}ª par: ")), 
                              int(input(f"Digite o segundo valor do {i}ª par: ")))
    #cada resultado é salvo na lista
    resultados.append(resultado) 

#repetição FOR para printar cada resultado utilizando a LISTA
for i in range(3):
    print(f"O valor da soma do {i+1}ª par é: {resultados[i]}") 