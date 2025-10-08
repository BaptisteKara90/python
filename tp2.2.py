nombres_premier = []

def nombre_premier (max_number):
    for num in range (2, max_number-1):
        isNombrePremier = True
        for num2 in range (2, num):
            if num == num2:
                continue
            if num % num2 == 0:
                isNombrePremier = False
                break
        if isNombrePremier:
            print (num)

nombre_premier(100)