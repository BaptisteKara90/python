def max (int1, int2):
    if int1 > int2:
        return int1
    else:
        return int2

first = input("premier chiffre : ")
seconde = input("deuxieme chiffre : ")

print(max(int(first), int(seconde)))


def compare(int1, int2):
    if int1 > int2:
        return 1
    elif int1 < int2:
        return -1
    else:
        return 0

print(compare(first, seconde))

def MaxCompare(int1, int2):
    maximum = max(int1, int2)
    comparer = compare(int1, int2)
    return maximum, comparer

print(MaxCompare(first, seconde))
