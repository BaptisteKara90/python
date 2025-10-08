import string

chaine1 = input("premiere chaine : ")
chaine2 = input("deuxieme chaine : ")



def normaliser(chaine):
    chaine = chaine.lower()
    chaine = chaine.replace(" ", "")
    transformation = str.maketrans(
        'àäâéèëêïîöôùüûÿŷç', 'aaaeeeeiioouuuyyc',
        string.punctuation
    )
    return chaine.translate(transformation)

def anagram(chaine1, chaine2):
    chaine1Transformed = list(normaliser(chaine1))
    chaine2Transformed = list(normaliser(chaine2))
    if sorted(chaine1Transformed) == sorted(chaine2Transformed):
        print("c'est un anagramme")
    else:
        print("c'est pas un anagramme")

anagram(chaine1, chaine2)