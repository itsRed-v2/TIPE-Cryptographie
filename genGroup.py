from functions.group import generatePrimeWithLargeDivisor, indicatrice_euler, generateGenerator, factor

def generateGroupAndGenerator(byteLength: int):
    q,r,p = generatePrimeWithLargeDivisor(byteLength)
    bitLength = p.bit_length()
    if bitLength <= 8*(byteLength - 1):
        print("Erreur: le nombre premier généré est trop petit.")
        print(f"Longueur de p: {bitLength} bits. Attendu: {8*byteLength} >= l > {8*(byteLength-1)}")

    # décomposition en facteurs premier de p - 1 = 2*r*q
    facteurs = [(q, 1)] + factor(2*r)
    print("facteurs:", facteurs)

    phi = indicatrice_euler(facteurs)
    print("phi =", phi)
    print(f"proportion de générateurs: {100*phi/(p-1):.1f}%")
    g = generateGenerator(p-1, facteurs)
    return p,g

p,g = generateGroupAndGenerator(256)
print((p,g))
print("bit length of p:", p.bit_length())

