nome = input()
salario_fixo = float(input())
total_vendas = float(input())
porcentagem_comissao = int(input())

# Cálculo da comissão
comissao = total_vendas * (porcentagem_comissao / 100)

# Cálculo do total a receber
total_receber = salario_fixo + comissao

# Saída
print(f"{nome} deve receber R$ {total_receber:.2f}")
