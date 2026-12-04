from functions.RSA import generateKeyPair as rsaKeyPair, chiffrementRSA, dechiffrementRSA, dechiffrementTRC
from functions.elgamal import generateKeyPair as egKeyPair, chiffrementElGamal, déchiffrementElGamal
from functions.primes import genere_nb_premier, genere_nb_premier_rabin, genere_nb_premier_crible_rabin, test_primalité, testPrimalitéFermat, MillerRabin
from matplotlib import pyplot as plt
import numpy as np
from math import sqrt
from random import randint
import time

def stats(msg: str, N, func):
    moy=0
    moycarree=0
    for i in range(N):
        start = time.time()
        func()
        end = time.time()
        elapsed = end - start
        a=elapsed * 1000

        moy+=a
        moycarree+=a**2
    moy /= N
    moycarree /= N
    ecart_type=sqrt(moycarree-moy**2)
    erreur = ecart_type/sqrt(N)
    print(msg,moy,erreur)
    return moy, erreur

N = 10
n = 2

def GenerationPlotRSA():
    sizes = []
    timesEg = []
    erreurEg = []
    timesRsa = []
    erreurRsa = []

    for keySize in range(128, 257, 128):
        sizes.append(keySize)

        moy,err = stats("eg", N, lambda: egKeyPair(keySize))
        timesEg.append(moy)
        erreurEg.append(err)

        moy,err = stats("rsa", n, lambda: rsaKeyPair(keySize))
        timesRsa.append(moy)
        erreurRsa.append(err)

    width = 40
    sizes = np.array(sizes)
    barEg = plt.bar(sizes - width/2,timesEg,width,yerr=erreurEg,label="ElGamal")
    plt.bar_label(barEg, fmt="%.3f ms")
    barRsa = plt.bar(sizes + width/2,timesRsa,width,yerr=erreurRsa,label="RSA")
    plt.bar_label(barRsa, fmt="%.3f ms")

    plt.xticks(sizes)
    plt.legend(loc="upper left")
    plt.xlabel("Taille de Clé (octets)")
    plt.ylabel("Temps d'exécution (ms)")
    plt.title("Temps d'exécution de la Génération de clé")
    plt.grid(axis="y")
    plt.show()

def chiffrementplot():
    sizes = []
    timesEg = []
    erreurEg = []
    timesRsa = []
    erreurRsa = []

    for keySize in range(128, 257, 128):
        sizes.append(keySize)

        egPub, _ = egKeyPair(keySize)
        rsaPub, _ = rsaKeyPair(keySize)

        moy,err = stats("Eg",N, lambda: chiffrementElGamal("Hello, world !", egPub, keySize))
        timesEg.append(moy)
        erreurEg.append(err)

        moy,err = stats("rsa",N, lambda: chiffrementRSA("Hello, world !", rsaPub, keySize))
        timesRsa.append(moy)
        erreurRsa.append(err)

    print(f"128 bytes: RSA est {timesEg[0]/timesRsa[0]:.2f} fois plus rapide que ElGamal")
    print(f"256 bytes: RSA est {timesEg[1]/timesRsa[1]:.2f} fois plus rapide que ElGamal")

    width = 40
    sizes = np.array(sizes)
    # plt.yscale("log")
    barEg = plt.bar(sizes - width/2,timesEg,width,yerr=erreurEg,label="ElGamal")
    plt.bar_label(barEg, fmt="%.3f ms")
    barRsa = plt.bar(sizes + width/2,timesRsa,width,yerr=erreurRsa,label="RSA")
    plt.bar_label(barRsa, fmt="%.3f ms")
    plt.xticks(sizes)
    plt.legend(loc="upper left")
    plt.xlabel("Taille de Clé (octets)")
    plt.ylabel("Temps d'exécution (ms)")
    plt.title("Temps d'execution du chiffrement (ElGamal / RSA)")
    plt.grid(axis="y")
    plt.show()


def dechiffrementplot():
    sizes = []
    timesEg = []
    erreurEg = []
    timesRsa = []
    erreurRsa = []
    timesRsaTrc = []
    erreurRsaTrc = []

    for keySize in range(128, 257, 128):
        sizes.append(keySize)

        egPub, egPrv = egKeyPair(keySize)
        rsaPub, rsaPrv = rsaKeyPair(keySize)
        egCipher = chiffrementElGamal("Hello, world !", egPub, keySize)
        rsaCipher = chiffrementRSA("Hello, world !", rsaPub, keySize)

        moy,err = stats("Eg",N, lambda: déchiffrementElGamal(egCipher, egPrv, keySize))
        timesEg.append(moy)
        erreurEg.append(err)

        moy,err = stats("rsa",N, lambda: dechiffrementRSA(rsaCipher, rsaPrv, keySize))
        timesRsa.append(moy)
        erreurRsa.append(err)

        moy,err = stats("rsatrc",N, lambda: dechiffrementTRC(rsaCipher, rsaPrv, keySize))
        timesRsaTrc.append(moy)
        erreurRsaTrc.append(err)

    # print(f"128 bytes: RSA est {timesEg[0]/timesRsa[0]:.2f} fois plus rapide que ElGamal")
    # print(f"256 bytes: RSA est {timesEg[1]/timesRsa[1]:.2f} fois plus rapide que ElGamal")

    width = 35
    sizes = np.array(sizes)
    # plt.yscale("log")
    barEg = plt.bar(sizes - width,timesEg,width,yerr=erreurEg,label="ElGamal")
    plt.bar_label(barEg, fmt="%.3f ms")
    barRsa = plt.bar(sizes,timesRsa,width,yerr=erreurRsa,label="RSA")
    plt.bar_label(barRsa, fmt="%.3f ms")
    barRsaTrc = plt.bar(sizes + width,timesRsaTrc,width,yerr=erreurRsaTrc,label="RSA TRC")
    plt.bar_label(barRsaTrc, fmt="%.3f ms")

    plt.xticks(sizes)
    plt.legend(loc="upper left")
    plt.xlabel("Taille de Clé (octets)")
    plt.ylabel("Temps d'exécution (ms)")
    plt.title("Temps d'execution du déchiffrement (ElGamal / RSA)")
    plt.grid(axis="y")
    plt.show()

def generationPremierPlot():
    sizes = []
    timesFermat = []
    erreurFermat = []
    timesMiller = []
    erreurMiller = []
    timesCribleMiller = []
    erreurCribleMiller = []

    for keySize in [64,128,256]:
        sizes.append(keySize)
        valeurMax = 2**(8*keySize) - 1

        moy,err = stats("fermat",n, lambda: genere_nb_premier(valeurMax))
        timesFermat.append(moy)
        erreurFermat.append(err)

        moy,err = stats("miller",n, lambda: genere_nb_premier_rabin(valeurMax,2))
        timesMiller.append(moy)
        erreurMiller.append(err)

        moy,err = stats("crible miller",n, lambda: genere_nb_premier_crible_rabin(valeurMax,2))
        timesCribleMiller.append(moy)
        erreurCribleMiller.append(err)

    width = 35
    sizes = np.array(sizes)
    barFermat = plt.bar(sizes - width,timesFermat,width,yerr=erreurFermat,label="ElGamal")
    plt.bar_label(barFermat, fmt="%.3f ms")
    barMiller = plt.bar(sizes,timesMiller,width,yerr=erreurMiller,label="RSA")
    plt.bar_label(barMiller, fmt="%.3f ms")
    barCribleMiller = plt.bar(sizes + width,timesCribleMiller,width,yerr=erreurCribleMiller,label="RSA TRC")
    plt.bar_label(barCribleMiller, fmt="%.3f ms")

    plt.xticks(sizes)
    plt.legend(loc="upper left")
    plt.xlabel("Taille de Clé (octets)")
    plt.ylabel("Temps d'exécution (ms)")
    plt.title("Temps d'execution de la génération de nombre premier.")
    plt.grid(axis="y")
    plt.show()

def testPremierPlot():
    sizes = []
    timesFermat = []
    erreurFermat = []
    timesMiller = []
    erreurMiller = []
    timesCribleMiller = []
    erreurCribleMiller = []

    N = 200

    for keySize in [128,256]:
        sizes.append(keySize)
        valeurMax = 2**(8*keySize) - 1

        x = randint(2,valeurMax)
        assert not test_primalité(x,2)

        def wrap(func):
            return lambda: func(randint(2,valeurMax))

        moy,err = stats("fermat",N, wrap(testPrimalitéFermat))
        timesFermat.append(moy)
        erreurFermat.append(err)

        moy,err = stats("miller",N, wrap(lambda x: MillerRabin(x,2)))
        timesMiller.append(moy)
        erreurMiller.append(err)

        moy,err = stats("crible miller",N, wrap(lambda x: test_primalité(x,2)))
        timesCribleMiller.append(moy)
        erreurCribleMiller.append(err)

    width = 35
    sizes = np.array(sizes)
    barFermat = plt.bar(sizes - width,timesFermat,width,yerr=erreurFermat,label="Fermat")
    plt.bar_label(barFermat, fmt="%.3f ms")
    barMiller = plt.bar(sizes,timesMiller,width,yerr=erreurMiller,label="Miller")
    plt.bar_label(barMiller, fmt="%.3f ms")
    barCribleMiller = plt.bar(sizes + width,timesCribleMiller,width,yerr=erreurCribleMiller,label="Crible Miller")
    plt.bar_label(barCribleMiller, fmt="%.3f ms")

    plt.xticks(sizes)
    plt.legend(loc="upper left")
    plt.xlabel("Taille de Clé (octets)")
    plt.ylabel("Temps d'exécution (ms)")
    plt.title("Temps d'execution du test de primalité")
    plt.grid(axis="y")
    plt.show()

# GenerationPlotRSA()
# chiffrementplot()
# dechiffrementplot()
# generationPremierPlot()
testPremierPlot()
