from os import system
system ('clear')

pesoOrigen = float(input('Peso original:\n'))
pesoFinal = float (input('Peso final:\n'))

def compresion(pesoOrigen, pesoFinal):
    return  ((pesoOrigen - pesoFinal)/pesoOrigen) * 100


print('Compresión:')
print(compresion(pesoOrigen, pesoFinal))