print('Escolha qual computador você deseja comprar.')

pc1 = 3650


print('Computador gamer, por 3670' \
'')

#descontos

print('Formas de pagamento')

print('''
Pagamentos à vista :

1. dinheiro/cheque:

10% de desconto.

2. À vista no cartão:

5% de desconto.
-
3. Em até duas vezes no cartão: 

preço normal

-
4. 3 ou mais vezes no cartão: 

20% de juros
''')

escolha = int(input('Qual das formas de pagamento acima você deseja, lembre-se de olhar os números de cada uma, e responda com números.  '))


if escolha == 1:  #valor * (porcentagem / 100)
    desconto = pc1 * 0.10
    pc1final = pc1 - desconto
    print(f'O preço final é de {pc1final}')
elif escolha == 2:
    desconto = pc1 * 0.05
    pc1final = pc1 - desconto
    print(f'O preço final é de {pc1final}')
elif escolha == 3:
    print(f'O preço final é de {pc1}')
elif escolha == 4:
    juros = pc1 * 0.2
    pc1final = pc1 + juros
    print(f'O preço final é de {pc1final}')
else:
    print('Valor inválido!')