'''
Nome = input ("Digite seu nome: ")
Idade = int (input("Digite sua idade: "))
Nota1 = float (input("Digite a sua nota: "))
Nota2 = float (input("Digite a segunda nota: ")) 
    
media = ( Nota1 + Nota2) /2


#Exibe o relatorio
print("\n--- Relatorio do aluno ---")
print(f" Nome: {Nome}")
print(f"Idade : {Idade} anos")
print(f"Nota1: {Nota1: .1f}")
print(f"Nota2: {Nota2: .1f}")
print(f"Media: {media: .1f}")
#Situacao do aluno

if media >= 7.0:  
    print("Situação: Aprovado")
elif media >= 5.0:
    print("Recuperacao")
else:
    print ("Reprovado")'''
'''Arroz = 24.90
Feijao = 8.50
Macarrao = 4.30
Molho de tomate = 3.70
Oleo de soja = 8.90'''
'''print("---Mercado---")
print(f"Arroz : R${Arroz: .2f}")
print(f"Feijao : R${Feijao: .2f}")
print(f"Macarrao : R${Macarrao: .2f}")
print(f"Molho de tomate : R${Molho de Tomate: .2f}")
print(f"Oleo de soja : R$8.90"){Oleo de soja: .2f}
resp_Arroz = input ("Deseja levar Arroz? [Sim/Nao]")
if resp_Arroz == "sim":
    total = total + Arroz'''
'''git add Teste.py
git commit -m "Exercicio"
git push origin main
'''
nome  = []
estado = []
idade = []
for i in range(3):
    candidato = input('nome: ')
    estado_canditado = input('estado: ')
    idade_candidato = int(input('idade: '))

    if idade_candidato >= 18:
        nome.append(candidato)
        estado.append(estado_canditado)
        idade.append(idade_candidato)
    else:
        print('A vaga é apenas para candidatos maiores de idade')
for i in range(len(nome)): 
    print(f'o candidato{nome[i]} está cadastrado')