# Crie um programa que gere uma senha aleatória de 12 caracteres, contendo pelo menos uma letra maiúscula, uma minúscula, um número e um caractere especial.
# Exiba a senha gerada.

import random  # Biblioteca usada para gerar escolhas aleatórias

# Função para gerar senha forte
def gerar_senha():
    # Definição dos conjuntos de caracteres disponíveis
    maiusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    minusculas = "abcdefghijklmnopqrstuvwxyz"
    numeros = "0123456789"
    especiais = "!@#$%&*"

    # Garantindo que a senha tenha pelo menos 1 de cada tipo
    senha = [
        random.choice(maiusculas),  # 1 letra maiúscula
        random.choice(minusculas),  # 1 letra minúscula
        random.choice(numeros),     # 1 número
        random.choice(especiais)    # 1 caractere especial
    ]

    # Concatena todos os caracteres possíveis
    todos_caracteres = maiusculas + minusculas + numeros + especiais

    # Adiciona mais 8 caracteres aleatórios (pode ser de qualquer tipo)
    senha.extend(random.choices(todos_caracteres, k=8))

    # Embaralha a lista para que os primeiros 4 não fiquem sempre previsíveis
    random.shuffle(senha)

    # Junta tudo em uma string e retorna
    return ''.join(senha)


# Teste da função
print(f"Senha gerada: {gerar_senha()}")
