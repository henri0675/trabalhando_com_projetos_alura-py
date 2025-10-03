# Crie um programa que solicite ao usuário o valor do saque e calcule quantas cédulas de cada tipo serão necessárias para entregar o valor.
# O programa deve garantir que o valor solicitado seja válido (múltiplo de 2, já que não há cédulas de R$ 1) e tratar erros de entrada caso não seja digitado um valor numérico válido.

def caixa_eletronico():
    # Lista das cédulas disponíveis no caixa
    cedulas = [100, 50, 20, 10, 5, 2]

    try:
        # Entrada do valor solicitado para saque
        valor = int(input("Digite o valor do saque: "))

        # Verifica se o valor é positivo
        if valor <= 0:
            print("Erro: O valor deve ser positivo.")

        # Verifica se o valor é múltiplo de 2 (não existem cédulas de 1 real neste caixa)
        elif valor % 2 != 0:
            print("Erro: O valor deve ser múltiplo de 2.")

        else:
            print("Cédulas entregues:")

            # Percorre cada cédula da lista
            for cedula in cedulas:
                # Calcula quantas cédulas cabem no valor atual
                quantidade = valor // cedula

                # Se for maior que 0, imprime a quantidade de cédulas
                if quantidade > 0:
                    print(f"{quantidade} cédulas de R$ {cedula}")

                    # Atualiza o valor restante após retirar essas cédulas
                    valor = valor % cedula

                    # Caso o usuário digite algo que não seja número
    except ValueError:
        print("Erro: Digite um valor numérico válido.")

    # Executa a função


caixa_eletronico()
