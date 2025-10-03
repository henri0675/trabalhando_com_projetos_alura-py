# Carlos trabalha em um cartório e precisa validar se um CPF informado pelo cliente tem o formato correto antes de prosseguir com o atendimento. O CPF deve conter exatamente 11 dígitos numéricos.
# Se a entrada contiver letras ou qualquer outro caractere que não seja um número, o programa deve exibir uma mensagem de erro.
# Crie um programa que peça ao usuário um número de CPF e verifique se ele tem 11 dígitos e contém apenas números.

print("=== VALIDAÇÃO DE CPF ===")

# Função que valida um CPF
def validar_cpf(cpf):

    # Verifica se todos os caracteres são números
    if not cpf.isdigit():
        return "Erro: O CPF deve conter apenas números."
    # Verifica se o CPF tem exatamente 11 dígitos
    if len(cpf) != 11:
        return "Erro: O CPF deve ter exatamente 11 dígitos."
    # Caso nenhuma das excessões seja verdadeira
    return "CPF válido."

# Entrada de dados pelo usuário
cpf = input("Digite seu CPF: ")
# Chama a função e mostra o resultado
print(validar_cpf(cpf))