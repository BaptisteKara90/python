def definir_puissance (j,i):
    return i + j*8

for i in range(8):

    for j in range(8):
        puissance = definir_puissance(j,i)
        if j==7 :
            print ("2^{0:02}".format(puissance))
        else :
            print("2^{0:02}".format(puissance), end=' ')