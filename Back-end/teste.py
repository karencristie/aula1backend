nome = "Karen"
sobrenome = "Nascimento"

#concatenação
nome_completo = nome + " " + sobrenome
nome_completo2 = (f" {nome} {sobrenome}")
print ("concatenação:", nome_completo)
print ("concatenação2:", nome_completo2)

#fatiamento
print("Primeira letra:", nome[0])
print("Ultimas 3 letras:", nome[1:]) #daposição 1 para frente
print("Últimas 3  letras:", nome[-3:])

#métodos principais
print("Maiúcula", nome.upper())
print("Minúculas", nome.lower())
print("Título", nome_completo.title())  #coloca as letras iniciais em maiusculo
print("Substituir", nome_completo.replace("Araujo", "Oliveira"))  #encontrar o Araujo e modificar por oliveira
print("split", nome_completo.split("a"))

#Funções
print("Minimo:", min(3,7,5))
print("maximo:", max(1,5,9,4,2,3,6))
print("Absoluto:", abs(-20))
print("Arredondar:", round(20.12321))
     

#Operações matemáticas
idade = 34
print("Idade:", idade)
print("Idade dobrada:",idade *2)
print("Idade dividida:", idade/2)
print("Potencia:",idade **2)
print("resto da divisão:", idade % 5)

#Operações com Float
altura = 1.63
print("Altura:" , altura)
print("Altura x 2:", altura*2)
print("Altura:3", altura/3)


print("Arredondado:", round(altura,1))


#Biblioteca
import math
print("Raiz quadrada:", math.sqrt(16))
print("PI:", math.pi)

#comparação bool
print("10>5?", 10>5)
print("10==5", 10==5)
print("10<5", 10<5)


#Uso em if
instrutor=True
ativo = False

if instrutor:
    print("É instrutor")
else:
    print("Não é instrutor")

print("Verdade" if instrutor else "Mentira")

#Revisão de Lista
cores= ["vermelho", "azul", "verde"]
print(cores)

#Acesso e fatiamento
print("primeira cor:", cores[0][1:])  #cor zero e caractere 1 em diante
print("2 cores", cores[1:])

#Métodos principais
#Adiciona
cores.append("amarelo")
print("Após append:",cores)

#Remove
cores.remove("verde")
print("Após remove:" , cores)

print("quantidade:",  len(cores))

print("Existe 'verde'?" "Amarelo" in cores)



cores2= cores.copy() #referente a não mudar uma variavel, se faz uma copia da lista
cores.append("Laranja")
print("cores1", cores)
print("cores2", cores2)
cores2[0] = "Cinza"
print("cores2", cores2)


#Tupla
par = (1,2,4)
print(par)
print("Primeiro", par[0])
print("ultima", par[-1])
#par[0]=6 >>>nao e possivel . Tupla é imutável
print("Comprimento:", len(par))
print("Existe 2?", 3 in par)


#Dicionário - sei que é dicionário pelas chaves e dois pontos:
config={"modo":"aula", "nivel":"inicial"}
print(config)
#Acesso
print("modo", config["modo"])
print("nivel", config.get("nivel"))

#Adição/alteração
config["turma"] = "Python 1"
print(config)


















