from functions.RSA import generateKeyPair as rsaKeyPair
from functions.RSA import chiffrementRSA,dechiffrementRSA,dechiffrementTRC
from functions.common import measure
from functions.elgamal import generateKeyPair as egKeyPair
from functions.elgamal import chiffrementElGamal,déchiffrementElGamal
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

        moy,err = stats(50, lambda: egKeyPair(keySize))
        timesEg.append(moy)
        erreurEg.append(err)

        moy,err = stats(5, lambda: rsaKeyPair(keySize))
        timesRsa.append(moy)
        erreurRsa.append(err)

    width = 25
    sizes = np.array(sizes)
    plt.bar(sizes - width/2,timesEg,width,yerr=erreurEg,label="ElGamal")
    plt.bar(sizes + width/2,timesRsa,width,yerr=erreurRsa,label="RSA")

    plt.xticks(sizes)
    plt.legend(loc="upper left")
    plt.grid()
    plt.xlabel("Taille de Clé")
    plt.ylabel("Temps d'exécution (ms)")
    plt.title("Temps d'exécution de la Génération de clé pour RSA")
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

    width = 25
    sizes = np.array(sizes)
    plt.yscale("log")
    plt.bar(sizes - width/2,timesEg,width,yerr=erreurEg,label="ElGamal")
    plt.bar(sizes + width/2,timesRsa,width,yerr=erreurRsa,label="RSA")
    plt.xticks(sizes)
    plt.legend(loc="upper left")
    plt.grid()
    plt.xlabel("Taille de Clé")
    plt.ylabel("Temps d'exécution (ms)")
    plt.title("Temps d'execution du chiffrement (ElGamal / RSA)")
    plt.show()  

#GenerationPlotRSA()
chiffrementplot()