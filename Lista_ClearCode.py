# EXERCÍCIO 1
def function():
    x = 5
    print(x)

# EXERCÍCIO 2
numero_um = 10
numero_dois = 20
resultado_soma = numero_um + numero_dois
print(resultado_soma)

# EXERCÍCIO 3
PI = 3.1415926
radius = int(input("Digite o valor do raio: "))
area = PI * radius * radius
print(area)

# EXERCÍCIO 4
def lista_nome(nome):
    print(f"Hello, {nome}!")
nomes = ["John", "Jane", "Mike"]
for nome in nomes:
    lista_nome(nome)

# EXERCÍCIO 5
try:
    x = int(input("Enter a number: "))
    x = x + 10
    print(x)
except:
    print("Precisa ser um numero inteiro")

