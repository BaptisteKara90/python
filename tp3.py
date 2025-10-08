import string


def normaliser(chaine):
    chaine = chaine.lower()
    chaine = chaine.replace(" ", "")
    transformation = str.maketrans(
        'àäâéèëêïîöôùüûÿŷç', 'aaaeeeeiioouuuyyc',
        string.punctuation
    )
    return chaine.translate(transformation)


def palindrome(word):
    if word == word[::-1]:
        return print("c'est un palindrome")
    else:
       return print("c'est pas un palindrome")

palindrome(input("tape un mot : "))



def palindrome_sentence(sentence):
    new_sentence = normaliser(sentence)
    if new_sentence == new_sentence[::-1]:
        return print("c'est un palindrome")
    else:
        return print("c'est pas un palindrome")

palindrome_sentence(input("tape une phrase : "))