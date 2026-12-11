print(20+20+20+7)
print(1+1.2)
a = 10
b = 20


idade = 15
vorto = "votor"
print(f"meu nome é {vorto} e eu tenho {idade} anos")

idade, vorto = (15, 'votor')
print(f"meu nome é {vorto} e eu tenho {idade} anos")


PINTRO = 3.1415

#camel case
primeiroNomePessoa = "nicolas"
#pascal case
PrimeiroNomePessoa = "nicolas"
#snake case
primeiro_nome_pessoa = "nicolas"
#screaming snake case
PRIMEIRO_NOME_PESSOA = "nicolas"
#kebab case
#primeiro-nome-pessoa == "nicolas"
# screaming kebab case
#PRIMEIRO-NOME-PESSOA == "nicolas"
#adicionar dois nomes e somar para ver se funciona, lembrar de usar '{}' e 'f'

#snake case pra variaveis, funcoes e metodos
#pascal case para classses
#SCREAMING_SNAKE_CASE para contante
preco = 10
preco_convertido = float(preco)
preco_dividido = preco/2
print(preco)
print(preco_convertido)
print(preco_dividido)
preco_interissimo = int(5.9)
print(preco_interissimo)

idade_nicolas = "14"
print(type(idade_nicolas))
idade_int = int(idade_nicolas)
print(type(idade_int))
#nome_convertido = float(primeiro_nome_pessoa)
#ValueError: could not convert string to float: 'nicolas'

#input é utilizado quando queremos ler dados da entrada padrão (telcaod). ela recebe um argumento do tiop]

a = input("digite numerro")
b = input("digita outro prr")
a2 = float(a)
b2 = float(b)
print(a2+(b2*a2))

palavra1 = "roberto"
palavra2 = "palavra2"

print(palavra1, palavra2)
print(palavra1, palavra2, end = "...\n")
print(palavra1, palavra2, sep="-")
      