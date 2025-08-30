# Apresentação
print("Bem-vindo ao banco do Luís Felipe Soares de Oliveira.")

# Obtendo informações necessárias do usuário, sobre o valor do pedido, e parcelamentos
Valor_Pedido = float(input("Qual o valor do pedido? :"))
Parcelas = int(input("Parcelado em quantas vezes? :"))

# Condicional para caso o parcelamento for menor que 4
if (Parcelas < 4):
    # Cálculo de divisão, para verificar o valor de cada parcela, printando o resultado depois
    Calculo = Valor_Pedido / Parcelas
    print(f"Valor de cada parcela: {Calculo:.2f}")
    print(f"Valor total a pagar: {Valor_Pedido:.2f}")

# Condicional para caso o número de parcelas for maior ou igual a 4, e menor que 6
elif (3 < Parcelas < 6):
    # Calculando o valor do juros, e somando ao valor total da compra
    Juros = Valor_Pedido * (4 / 100)
    Total = Valor_Pedido + Juros
    # Identificando o valor de cada parcela com juros
    Parcela_Juros = Total / Parcelas

    # printando o valor do total a ser pago, e o de cada parcela
    print(f"O valor das parcelas é de: R$ {Parcela_Juros:.2f}")
    print(f"O valor total a pagar, é de: R$ {Total:.2f}")

# repetindo o processo acima
elif (5 < Parcelas < 9):
    Juros = Valor_Pedido * (8 / 100)
    Total = Valor_Pedido + Juros
    Parcela_Juros = Total / Parcelas

    print(f"O valor das parcelas é de: R$ {Parcela_Juros:.2f}")
    print(f"O valor total a pagar, é de: R$ {Total:.2f}")

elif (8 < Parcelas < 13):
    Juros = Valor_Pedido * (16 / 100)
    Total = Valor_Pedido + Juros
    Parcela_Juros = Total / Parcelas

    print(f"O valor das parcelas é de: R$ {Parcela_Juros:.2f}")
    print(f"O valor total a pagar, é de: R$ {Total:.2f}")

# Condicional para caso o número de parcelas for maior ou igual a 13
    # Utilizei "else" por não ser necessário ser específico para números maiores que 12
else:
    Juros = Valor_Pedido * (32 / 100)
    Total = Valor_Pedido + Juros
    Parcela_Juros = Total / Parcelas

    print(f"O valor das parcelas é de: R$ {Parcela_Juros:.2f}")
    print(f"O valor total a pagar, é de: R$ {Total:.2f}")
