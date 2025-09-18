print("################ Revisão String ###############")
nome = "pablo"
sobrenome = "araujo"

# Concatenção
nome_completo = nome +" " +sobrenome
nome_completo2 = f"{nome} {sobrenome}"
print(nome_completo)

# Fatiamento
print("Primeira letra:", nome[0])
print("ultima 3 letras:", nome[1:45])

# Métodos Principais
print("Maiuscula:", nome.upper())
print("Minuscula:", nome.lower())
print(nome_completo)
print("Titulo:", nome_completo.title())
print("Titulo:", nome_completo.title().replace("Araujo", "Oliveira"))
print("split:", nome_completo.split("a"))

print("################ Revisão Inteiro ###############")
idade = 34

print("Idade:" , idade)
print("Idade x 2:" , idade * 2)
print("Idade : 2:" , idade / 2)
print("Potência:" , idade ** 2)
print("Restp da divisão:" , idade % 5)

# Funções 
print("Minimo", min(3,7,1,2,3,5,7,4,2,9))
print("Máximo", max(3,7,1,2,3,5,7,4,2,9))
print("Absoluto", abs(-20))
print("Arredondar", round(20.12321))

print("################ Revisão Float ###############")
altura = 1.71

# Operações com float
print("Altura:",altura)
print("Altura x 2:",altura *2)
print("Altura : 3 ",altura/3)

# Operações com float
print("Arredondado:", round(altura,1))

# Biblioteca
import math
print("Raiz qudrada:", math.sqrt(16))
print("PI:", math.pi)

print("################ Revisão Boolean ###############")
instrutor = False
ativo = False

# Comparações retornam bool
print("10 > 5?", 10 > 5)
print("10 == 5?", 10 == 5)
print("10 < 5?", 10 < 5)

# Uso em if
if instrutor:
    print("É instrutor")
else:
    print("Não é instrutor")

print("Verdade" if instrutor else "Mentira")

print("################ Revisão Lista ###############")
cores = ["vermelho", "azul", "verde"]
print(cores)

#Acesso e fatiamento
print("Primeira cor:", cores[1][1:])
print("2 cores:", cores [1:])

# Métodos principais
# Adiciona
cores.append("Amarelo")
print("Após append:", cores)

# Remove
cores.remove("verde")
print("Após remove:", cores)

print("Quantidade:", len(cores))

print("Existe 'verde'?", "Amarelo" in cores)



cores2 = cores.copy()
cores.append("Laranja")

print("cores1", cores)
print("cores2", cores2)
cores2[0] = "Cinza"
print("cores2", cores2)

cores3 = ["laranja", ("Azul", "Vermelho"), "Amarelo"]
print(cores3)
print("################ Revisão Tupla ###############")
par = (1,2,4)
print(par)
print("Primeiro", par[0])
print("Ultimo", par[-1])



print("Comprimento", len(par))
print("Existe 2?", 3 in par)

print("################ Revisão Dicionário ###############")
config = {"modo": "aula", "nivel": "inicial", "nivel": "intermediario"}
print(config)

#Acesso
print("nivel", config["nivel"])
print("nivel", config.get("nivel"))

#Adição/alteração
config["turma"] = "Python 1"
print(config)

# Métodos principais
print("Chaves", config.keys())
print("valores", config.values())
print("items", config.items())
