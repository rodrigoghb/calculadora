def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a,b):
    return a * b

def main():
    x = int(input('x? '))
    y = int(input('y? '))

    sum = soma(x, y)
    print(f'desgraça online games = {sum}')

    sub = subtracao(x,y)
    print(f'bostas e merdas = {sub}')

    multi = multiplicacao(x,y)
    print(f'multiplicacao = {multi}')

main()