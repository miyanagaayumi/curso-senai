valor_da_compra = float(input("digite o valor da compra: "))

if valor_da_compra > 100.00:
    valor_final = valor_da_compra * 0.10
else:
    valor_final = valor_da_compra

print("valor da compra:", valor_final)