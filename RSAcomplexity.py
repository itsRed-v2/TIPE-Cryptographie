from functions.RSA import generateKeyPair as rsaKeyPair, chiffrementRSA
from functions.elgamal import generateKeyPair as egKeyPair, chiffrementElGamal
from matplotlib import pyplot as plt
import numpy as np
from math import sqrt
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

def GenerationPlotRSA():
    sizes = []
    timesEg = []
    erreurEg = []
    timesRsa = []
    erreurRsa = []

    for keySize in range(128, 257, 128):
        sizes.append(keySize)

        moy,err = stats("eg", 50, lambda: egKeyPair(keySize))
        timesEg.append(moy)
        erreurEg.append(err)

        moy,err = stats("rsa", 5, lambda: rsaKeyPair(keySize))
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

        moy,err = stats("Eg",50, lambda: chiffrementElGamal("Hello, world !", egPub, keySize))
        timesEg.append(moy)
        erreurEg.append(err)

        moy,err = stats("rsa",50, lambda: chiffrementRSA("Hello, world !", rsaPub, keySize))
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
    plt.show()

# GenerationPlotRSA()
chiffrementplot()
