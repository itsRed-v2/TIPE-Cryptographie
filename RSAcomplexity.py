from functions.RSA import generateKeyPair as rsaKeyPair, chiffrementRSA, dechiffrementRSA, dechiffrementTRC
from functions.elgamal import generateKeyPair as egKeyPair, chiffrementElGamal, déchiffrementElGamal
from functions.primes import genere_nb_premier_fermat, genere_nb_premier_rabin, genere_nb_premier_crible_rabin, test_primalité, testPrimalitéFermat, testPrimalitéMillerRabin
from matplotlib import pyplot as plt
import numpy as np
from math import sqrt
from random import randint
import time

def measure(func):
    start = time.time()
    func()
    end = time.time()
    elapsed = end - start
    return elapsed * 1000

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

def plot_style(sizes, data, title, width = 40, ax = None):
    show = False
    if ax == None:
        show = True
        fig, ax = plt.subplots()
    sizes = np.array(sizes)
    for i in range(len(data)):
        times, erreur, label = data[i]
        offset = (2*i - len(data) + 1)*(width/2)
        bar = ax.bar(sizes + offset,times,width,yerr=erreur,label=label)
        ax.bar_label(bar, fmt="%.3f ms")

    ax.set_xticks(sizes)
    ax.legend(loc="upper left")
    ax.set_xlabel("Taille des entiers (octets)")
    ax.set_ylabel("Temps d'exécution (ms)")
    ax.set_title("Temps d'exécution: " + title)
    ax.grid(axis="y")
    if show:
        plt.show()

N = 50
n = 2

def GenerationPlotRSA():
    sizes = []
    timesEg = []
    erreurEg = []
    timesRsa = []
    erreurRsa = []

    for keySize in [128,256]:
        sizes.append(keySize)

        moy,err = stats("eg", N, lambda: egKeyPair(keySize))
        timesEg.append(moy)
        erreurEg.append(err)

        moy,err = stats("rsa", n, lambda: rsaKeyPair(keySize))
        timesRsa.append(moy)
        erreurRsa.append(err)

    plot_style(sizes, [
        (timesEg, erreurEg, "ElGamal"),
        (timesRsa, erreurRsa, "RSA")
        ], "Génération de clé")

def chiffrementplot():
    sizes = []
    timesEg = []
    erreurEg = []
    timesRsa = []
    erreurRsa = []

    for keySize in [128,256]:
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

    plot_style(sizes, [
        (timesEg, erreurEg, "ElGamal"),
        (timesRsa, erreurRsa, "RSA")
        ], "Chiffrement")

def dechiffrementplot():
    sizes = []
    timesEg = []
    erreurEg = []
    timesRsa = []
    erreurRsa = []
    timesRsaTrc = []
    erreurRsaTrc = []

    for keySize in [128,256]:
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

    plot_style(sizes, [
        (timesEg, erreurEg, "ElGamal"),
        (timesRsa, erreurRsa, "RSA"),
        (timesRsaTrc, erreurRsaTrc, "RSA TRC")
        ], "Déchiffrement", width=35)

def generationPremierPlot():
    sizes = []
    timesFermat = []
    erreurFermat = []
    timesMiller = []
    erreurMiller = []
    timesCribleMiller = []
    erreurCribleMiller = []

    for keySize in [128,256]:
        sizes.append(keySize)
        valeurMax = 2**(8*keySize) - 1

        moy,err = stats("fermat",n, lambda: genere_nb_premier_fermat(valeurMax))
        timesFermat.append(moy)
        erreurFermat.append(err)

        moy,err = stats("miller",n, lambda: genere_nb_premier_rabin(valeurMax,2))
        timesMiller.append(moy)
        erreurMiller.append(err)

        moy,err = stats("crible miller",n, lambda: genere_nb_premier_crible_rabin(valeurMax,2))
        timesCribleMiller.append(moy)
        erreurCribleMiller.append(err)

    plot_style(sizes, [
        (timesFermat, erreurFermat, "Fermat"),
        (timesMiller, erreurMiller, "Miller-Rabin"),
        (timesCribleMiller, erreurCribleMiller, "Crible + Miller-Rabin")
        ], "Génération de nombres premiers", width=35)

def testPremierPlot():
    sizes = []
    data = [
            ([],[], "Fermat"), # Moyenne, equart-type
            ([],[], "Miller-Rabin"),
            ([],[], "Crible + Miller-Rabin")
    ]
    N = 100

    for keySize in [128,256]:
        print("KeySize:", keySize)
        sizes.append(keySize)
        valeurMax = 2**(8*keySize) - 1

        moy = np.array([0.0,0.0,0.0])
        moycarre = np.array([0.0,0.0,0.0])
        for i in range(N):

            x = randint(2,valeurMax)
            while test_primalité(x,2):
                print("Oups: premier !")
                x = randint(2,valeurMax)

            t = measure(lambda: testPrimalitéFermat(x))
            moy[0] += t
            moycarre[0] += t*t
            t = measure(lambda: testPrimalitéMillerRabin(x,2))
            moy[1] += t
            moycarre[1] += t*t
            t = measure(lambda: test_primalité(x,2))
            moy[2] += t
            moycarre[2] += t*t

        moy = moy / N
        moycarre = moycarre / N
        ecart_type = np.sqrt(moycarre-moy**2)
        erreur = ecart_type / np.sqrt(N)

        for i in range(3):
            data[i][0].append(moy[i])
            data[i][1].append(erreur[i])

    plot_style(sizes, data, "Test de primalité", width=35)

def de_chiffrementplot():
    sizes = []
    chEg = ([],[], "ElGamal")
    deEg = ([],[], "ElGamal")
    chRsa = ([],[], "RSA")
    deRsa = ([],[], "RSA")
    deRsaTrc = ([],[], "RSA (TRC)")

    for keySize in [128,256]:
        sizes.append(keySize)

        egPub, egPrv = egKeyPair(keySize)
        rsaPub, rsaPrv = rsaKeyPair(keySize)
        egCipher = chiffrementElGamal("Hello, world !", egPub, keySize)
        rsaCipher = chiffrementRSA("Hello, world !", rsaPub, keySize)

        moy,err = stats("Eg",N, lambda: chiffrementElGamal("Hello, world !", egPub, keySize))
        chEg[0].append(moy)
        chEg[1].append(err)

        moy,err = stats("rsa",N, lambda: chiffrementRSA("Hello, world !", rsaPub, keySize))
        chRsa[0].append(moy)
        chRsa[1].append(err)

        moy,err = stats("Eg",N, lambda: déchiffrementElGamal(egCipher, egPrv, keySize))
        deEg[0].append(moy)
        deEg[1].append(err)

        moy,err = stats("rsa",N, lambda: dechiffrementRSA(rsaCipher, rsaPrv, keySize))
        deRsa[0].append(moy)
        deRsa[1].append(err)

        moy,err = stats("rsatrc",N, lambda: dechiffrementTRC(rsaCipher, rsaPrv, keySize))
        deRsaTrc[0].append(moy)
        deRsaTrc[1].append(err)

    fig, axs = plt.subplots(1,2,sharey=True)
    plot_style(sizes, [chEg,chRsa], "Chiffrement", width=35, ax=axs[0])
    plot_style(sizes, [deEg,deRsa,deRsaTrc], "Déchiffrement", width=35, ax=axs[1])
    fig.suptitle("Comparaison des temps d'exécution: chiffrement et déchiffrement")
    plt.show()

# GenerationPlotRSA()
# chiffrementplot()
# dechiffrementplot()
# generationPremierPlot()
# testPremierPlot()

de_chiffrementplot()
