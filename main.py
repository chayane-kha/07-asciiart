""" Imports et définition des variables globales"""

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument
      selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici

    o = [1]
    c = [s[0]]
    k = 1
    while k < len(s):
        if s[k] == s[k-1]:
            o[-1] += 1
            k +=1
        else :
            c.append(s[k])
            o.append(1)
            k += 1

    return list(zip(c, o, strict=True))


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon 
    un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici

    # cas de base
    if s == "":
        return []
    # recherche nombre de caractères identiques au premier
    k = 1
    while k < len(s) and s[0] == s[k]:
        k += 1
    # appel récursif

    return [(s[0], k)] + artcode_r(s[k:])

#### Fonction principale


def main():
    """programme principal"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
