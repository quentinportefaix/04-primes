
#### Fonction secondaire

def isprime(p):
    """
    Vérifie si un entier est un nombre premier.

    Args:
        p (int): nombre entier à tester.

    Returns:
        bool: True si p est premier, False sinon.
    """

# Un nombre premier est > 1
    if p <= 1:
        return False
    
    # 2 et 3 sont premiers
    if p <= 3:
        return True
    
    # Éliminer les multiples de 2 et 3
    if p % 2 == 0 or p % 3 == 0:
        return False
    
    # Vérifier les diviseurs jusqu'à √p
    i = 5
    while i * i <= p:
        if p % i == 0 or p % (i + 2) == 0:
            return False
        i += 6
    return True

#### Fonction principale


def main():
    """Teste la fonction isprime et affiche les nombres premiers de 0 à 99."""

    # vos appels à la fonction secondaire ici
    print("Test de la fonction isprime :")
    print("2 est premier ?", isprime(2))
    print("4 est premier ?", isprime(4))
    print("17 est premier ?", isprime(17))
    print("20 est premier ?", isprime(20))
    print()


    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
