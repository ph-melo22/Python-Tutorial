# Estudos de Python.
# Sempre bom ter um ambiente de testes para aprender e praticar a linguagem.

# ============================================================
# VARIÁVEIS
# Armazenam valores na memória para usar depois.
# Python não exige declarar o tipo — ele descobre sozinho.
# ============================================================

inteiro   = 10          # int   → número inteiro
decimal   = 3.14        # float → número com casa decimal
texto     = "Python"    # str   → sequência de caracteres (string)
verdadeiro = True       # bool  → verdadeiro (True) ou falso (False)

# ============================================================
# STRINGS (str)
# Texto entre aspas simples ' ' ou duplas " ".
# ============================================================

nome      = "Maria"
sobrenome = 'Silva'

# Concatenação (juntar strings)
nome_completo = nome + " " + sobrenome
print(nome_completo)        # Maria Silva

# f-string: forma moderna de inserir variáveis dentro de texto
print(f"Olá, {nome}!")      # Olá, Maria!

# Métodos úteis de string
print(nome.upper())         # MARIA  → tudo maiúsculo
print(nome.lower())         # maria  → tudo minúsculo
print(len(nome))            # 5      → quantidade de caracteres

# ============================================================
# PRINT
# Exibe valores no terminal. Pode receber múltiplos argumentos.
# ============================================================

print("Simples")
print("Soma:", 2 + 3)           # Soma: 5
print("A" + "B" + "C")         # ABC
print(nome, sobrenome, sep="-") # Maria-Silva (sep define o separador)
print("Linha 1\nLinha 2")       # \n pula uma linha

# ============================================================
# TYPE
# Retorna o tipo de qualquer variável ou valor.
# ============================================================

print(type(inteiro))    # <class 'int'>
print(type(decimal))    # <class 'float'>
print(type(texto))      # <class 'str'>
print(type(verdadeiro)) # <class 'bool'>

# Conversão entre tipos (casting)
numero_texto = "42"
print(type(numero_texto))       # <class 'str'>
convertido = int(numero_texto)  # str → int
print(type(convertido))         # <class 'int'>
print(convertido + 8)           # 50

# ============================================================
# CÁLCULOS BÁSICOS
# ============================================================

a = 1
b = 2
c = 3  

print(a + b)        # 3   → adição
print(b - a)        # 1   → subtração
print(a * b)        # 2   → multiplicação
print(c / b)        # 1.5 → divisão (sempre float)
print(c // b)       # 1   → divisão inteira (descarta decimal)
print(c % b)        # 1   → módulo (resto da divisão)
print(b ** c)       # 8   → potência (2³)

# Sua expressão original: a + b * b ** c
# Ordem: b**c = 8, depois b*8 = 16, depois a+16 = 17
print(a + b * b ** c)   # 17

# ============================================================
# FORMATAÇÃO EM STRINGS
# Formas de montar textos com variáveis e controlar aparência.
# ============================================================

produto = "café"
preco   = 4.5
qtd     = 3

# f-string (mais comum e legível)
print(f"{produto} custa R$ {preco:.2f}")        # café custa R$ 4.50
print(f"Total: R$ {preco * qtd:.2f}")           # Total: R$ 13.50

# Largura e alinhamento
print(f"{'Item':<10} {'Preço':>8}")             # alinha esquerda / direita
print(f"{produto:<10} {preco:>8.2f}")

# .format() — estilo mais antigo, ainda válido
print("Produto: {} | Qtd: {}".format(produto, qtd))

# % — estilo legado (evite em código novo)
print("Preço: %.2f" % preco)                    # Preço: 4.50

# ============================================================
# LISTAS E SLICING
# Lista: coleção ordenada e mutável de itens.
# ============================================================

frutas = ["maçã", "banana", "uva", "pera", "abacaxi"]

print(frutas[0])        # maçã    → primeiro item (índice 0)
print(frutas[-1])       # abacaxi → último item
print(len(frutas))      # 5       → tamanho da lista

# Slicing: fatia [início:fim:passo]  (fim não é incluído)
print(frutas[1:3])      # ['banana', 'uva']
print(frutas[:2])       # ['maçã', 'banana']      → do começo até índice 2
print(frutas[2:])       # ['uva', 'pera', 'abacaxi'] → do índice 2 até o fim
print(frutas[::2])      # ['maçã', 'uva', 'abacaxi'] → de 2 em 2
print(frutas[::-1])     # lista invertida

# Modificar, adicionar e remover
frutas[0] = "morango"   # troca item
frutas.append("manga")  # adiciona no fim
frutas.insert(1, "kiwi")# insere na posição 1
frutas.remove("pera")   # remove pela valor
ultimo = frutas.pop()   # remove e retorna o último
print(frutas)

# ============================================================
# BOOLEANOS E OPERADORES DE COMPARAÇÃO
# Resultado de uma comparação sempre é True ou False.
# ============================================================

x = 10
y = 3

print(x == y)   # False → igual
print(x != y)   # True  → diferente
print(x > y)    # True  → maior
print(x < y)    # False → menor
print(x >= 10)  # True  → maior ou igual
print(x <= 9)   # False → menor ou igual

# Operadores lógicos
print(x > 5 and y > 1)     # True  → os dois precisam ser True
print(x > 5 and y > 10)    # False → y > 10 é False
print(x > 5 or  y > 10)    # True  → basta um ser True
print(not (x == y))         # True  → inverte o resultado

# ============================================================
# IF, ELIF E ELSE
# Executa blocos diferentes conforme a condição.
# ============================================================

nota = 7.5

if nota >= 9:
    print("Aprovado com distinção")
elif nota >= 6:
    print("Aprovado")           # ← entra aqui
elif nota >= 4:
    print("Recuperação")
else:
    print("Reprovado")

# If em uma linha (ternário)
situacao = "maior" if x > y else "menor ou igual"
print(situacao)     # maior

# ============================================================
# FOR
# Repete um bloco para cada item de uma sequência.
# ============================================================

# Iterar sobre lista
for fruta in frutas:
    print(fruta)

# range(fim), range(início, fim), range(início, fim, passo)
for i in range(5):
    print(i, end=" ")       # 0 1 2 3 4
print()

for i in range(1, 11, 2):
    print(i, end=" ")       # 1 3 5 7 9
print()

# enumerate: índice + valor ao mesmo tempo
for i, fruta in enumerate(frutas):
    print(f"{i}: {fruta}")

# Acumulando com for
soma = 0
for n in range(1, 6):       # 1 até 5
    soma += n
print(soma)                 # 15

# List comprehension: cria lista com uma linha
quadrados = [n ** 2 for n in range(1, 6)]
print(quadrados)            # [1, 4, 9, 16, 25]
