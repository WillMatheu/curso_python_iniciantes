print("Qual o Seu Nome?")

ano_atual = 2026
nome = input("Digite o seu nome ")
ano_de_Nascimento = int(input("Digite o Ano que você nasceu: "))
                          
idade = ano_atual - ano_de_Nascimento
print(f"Olá, {nome}, você tem {idade} anos de idade"    )

if idade >= 18:
    print(f"{nome}, você é maior de idade")

else:
    print(f"{nome}, você é menor de idade")