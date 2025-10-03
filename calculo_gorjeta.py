# João trabalha como garçom em um restaurante e precisa calcular a gorjeta que os clientes deixam ao pagar a conta.
# O restaurante sugere uma gorjeta de 10%, mas alguns clientes podem escolher dar mais ou menos.

# Crie um programa que peça ao usuário o valor da conta e a porcentagem de gorjeta.
# O programa deve calcular e exibir o valor da gorjeta e o total a ser pago.

def calculo_gorjeta(valor_conta, porcentagem):
    """
    Função que calcula o valor da gorjeta.
    valor_conta: valor total da conta
    porcentagem: porcentagem da gorjeta escolhida pelo cliente
    """
    return (porcentagem / 100) * valor_conta


print("=== SISTEMA DE CÁLCULO DE GORJETA ===")

# Entrada do usuário
valor_conta = float(input("Digite o valor total da conta: R$ "))
porcentagem = int(input("Digite a porcentagem da gorjeta (%): "))

# Cálculo da gorjeta
valor_gorjeta = calculo_gorjeta(valor_conta, porcentagem) # Chamando função

# Cálculo do total
total_pagar = valor_conta + valor_gorjeta

# Saída formatada
print(f"O valor da gorjeta é: R$ {valor_gorjeta:.2f}")
print(f"O valor total a ser pago é: R$ {total_pagar:.2f}")
