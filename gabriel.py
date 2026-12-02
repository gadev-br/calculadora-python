while True:
    resultado = 0
    '''Opçoes da calculadora'''

    print('1 - SOMA (+)')
    print('2 - SUBTRAÇÃO (-)')
    print('3 - MULTIPLICAÇÃO (*)')
    print('4 - DIVISÃO (/)')

    '''Pede qual opçao'''

    opçao = input('Qual operação deseja fazer?: ')
    if opçao not in ('1', '2', '3', '4'):
        print('Tente novamente!')
    numero1 = float(input('Digite o primeiro numero: '))
    numero2 = float(input('Dgite o segundo numero: '))
    if opçao == '1':
        resultado = numero1 + numero2

        resultado  = numero1 - numero2

    elif opçao == '3':
        resultado = numero1 * numero2
    elif opçao == '4':
        if numero2 == 0:
            print('Não é possivel dividir por 0. Escolha outro numero')
            continue
        resultado = numero1 / numero2
    print(f'Resultado: {resultado}')

    continuar = str(input('Deseja continuar? (s/n): ')).lower()
    if continuar == 'n':
        break
print('Voce saiu do programa com exito!')