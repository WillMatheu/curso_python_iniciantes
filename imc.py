nome = input("Qual seu nome? ")
altura = float(input("Qual a sua Altura(m)? "))
peso = float(input("Qual o seu Peso(Kg)"))

imc = peso / (altura **2)

if imc > 0 and imc < 18.5:
    print("Você está abaixo do Peso")
    
elif imc >= 18.5 and imc < 25:
    print("Você está no Peso Ideal")
elif imc >= 25 and imc > 30:
    print("Você está em Sobrepeso")
elif imc >= 30 and imc < 35:
    print("Você está em Obesidade Grau 1")
elif imc >= 35 and imc < 40:
    print("Você está em Obesidade Grau 2")
elif imc > 40:
    print("Você está em Obesidade Grau 3")

else: 
    print("Peso ou Altura Inválido!")
    
print(f"{nome}, seu Peso é: {peso}kg e sua Altura é: {altura}m ")
print(f"Vocé está com IMC de: {imc:2f}")