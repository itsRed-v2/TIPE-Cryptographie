from functions.group import generateGenerator, testGenerateurNaif, testGenerateurOpti, generatePrimeWithLargeDivisor, factor
from functions.primes import genere_nb_premier_crible_rabin
import time
import matplotlib.pyplot as plt
import numpy as np
from math import sqrt

def measure(func, nom = None):
    start = time.time()
    func()
    end = time.time()
    elapsed = end - start
    if nom:
        print(f"'{nom}': {elapsed:.6f}")
    return elapsed

def genereGenerateurNaif(p):
    g = 1
    while True:
        g += 1
        if testGenerateurNaif(g, p):
            return g

def stats(msg: str, N, func):
    moy=0
    moycarree=0
    for i in range(N):
        a = measure(func)
        moy+=a
        moycarree+=a**2
    moy /= N
    moycarree /= N
    ecart_type=sqrt(moycarree-moy**2)
    erreur = ecart_type/sqrt(N)
    print(f"{msg}: moy {moy:.3f}, err {erreur:.3f}")
    return moy, erreur

def traceOpti():
    sizes = np.arange(8,129,8)
    times = np.zeros(np.shape(sizes))
    err = np.zeros(np.shape(sizes))

    for i in range(len(sizes)):
        s = int(sizes[i])
        print("nombre de bytes", s)
        q,r,p = generatePrimeWithLargeDivisor(s)
        factorisation = [(q,1)] + factor(2*r)
        print("p =", p)
        times[i], err[i] = stats(f"Generateur pour p = {p}", 50, lambda: generateGenerator(p-1, factorisation))

    plt.errorbar(sizes,times,label="opti",yerr=err)
    plt.legend(loc="upper left")
    plt.xlabel("Taille des entiers (octets)")
    plt.ylabel("Temps d'exécution (s)")
    plt.title("Temps d'exécution: test du caractère générateur")
    plt.grid()
    plt.show()

def traceNaif():
    sizes = []
    times = []

    for s in range(8,27,1):
        print("nombre de bits", s)
        n = 2**s
        for j in range(3):
            p = genere_nb_premier_crible_rabin(n,2)
            sizes.append(p)
            times.append(measure(lambda: genereGenerateurNaif(p), f"Generateur pour p = {p}"))

    plt.plot(sizes,times,"+r",label="naif")
    plt.legend(loc="upper left")
    plt.xlabel("Taille des entiers (valeur de p)")
    plt.ylabel("Temps d'exécution (s)")
    plt.title("Temps d'exécution: test du caractère générateur")
    plt.grid(which="both")
    plt.semilogx()
    # plt.loglog()
    plt.show()

# traceOpti()
traceNaif()
