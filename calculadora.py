# calculadora
numero_1 = float(input('Digite qualquer numero: '))
numero_2 = float(input('Digite qualquer numero: '))
equaçao = input('Escolha a operação (+, -, /, *): ')

if equaçao == '+':
    resultado = numero_1 + numero_2
elif equaçao == '-':
    resultado = numero_1 - numero_2
elif equaçao == '/':
    if numero_2 == 0:
        print('Erro: divisão por zero.')
        resultado = None
    else:
        resultado = numero_1 / numero_2
elif equaçao == '*':
    resultado = numero_1 * numero_2
else:
    print('Operação inválida.')
    resultado = None

if resultado is not None:
    print(f'{numero_1} {equaçao} {numero_2} = {resultado}')