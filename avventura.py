#!/usr/bin/env python3

import subprocess
subprocess.run("cls", shell=True)

print("Scegli un villaggio dove andare:Il villaggio di Ferrum, La città dei maghi, La civiltà delle caverne ")
villaggio = input("Inserisci il nome del villaggio: ")
while villaggio not in ["Ferrum", "maghi", "caverne"]:
    print("Villaggio non valido. Riprova.")
    villaggio = input("Inserisci il nome del villaggio: ")

if villaggio == "Ferrum":
    print("\nUno dei nani abitanti in quel luogo ti accompagna per il villaggio.\nNano: \"Noi della comunità di Ferrum ti ringraziamo infinitamente per aver scelto noi, le nostre caverne sono infestate da mostri orribili\ncomandati da Thorn\"")
    print("Vi fermate davanti ad una piazza, ci sono tre negozi: Armaiolo, Meccanico, Pirotecnica ")
    negozio = input("Inserisci il nome del negozio: ")
    while negozio not in ["Armaiolo", "Meccanico", "Pirotecnica"]:
        print("Negozio non valido. Riprova.")
        negozio = input("Inserisci il nome del negozio: ")

    if negozio == "Armaiolo":
      print("\nEntri nel negozio del armaiolo e lo trovi bloccato nella stanza di fusione del ferro con la porta che si sta chiudendo,\nCosa fai? Tiri la leva bloccando la macchina (1) oppure provi a bloccare la porta (2)")
      S = input("Inserisci la tua scelta: ")
      while S not in ["1", "2"]:
        print("Scelta non valida. Riprova.")
        S = input("Inserisci la tua scelta: ")
    if S == "1":
        print("La macchina si blocca, il nano esce, ti ringrazia e ti porge una gemma, non ti dice cosa fa ma ti dice solo che sarà utile")
        P = "gemma"
    else: 
        print("Inserisci un asta di ferro nella porta, la forza di chiususra distrugge la barra di ferro e chiude il nano dentro\nMissione fallita")

    if negozio == "Meccanico":
      print("\nEntri nel officina del meccanico e lo trovi intento a riparare una vecchia macchina ma non trova un ultimo componente, ti chiede di andarlo a prendere,\npuoi andare a prendere l'ingranaggio e portarglielo (1) oppure prendere un ingranaggio d'oro con scritto di non toccare mentre il meccanico è distratto")
      S = input("Inserisci la tua scelta: ")
      while S not in ["1", "2"]:
        print("Scelta non valida. Riprova.")
        S = input("Inserisci la tua scelta: ")
    if S == "1":
        print("Gli porti l'ingranaggio, ti ringrazia e ti porge dalle sue mani il fatidico ingranaggio d'oro come ringraziamento")
        P = "ingranaggio"
    else: 
      print("Prendi l'ingranaggio d'oro, il meccanico però ti vede, prende una chiave inglese e ti stordisce ")
      print("Missione Fallita")

    if negozio == "Pirotecnica":
      print("\nEntri nel negozio di pirotecnica del signor Gianfranco, un anziano un pò piromane, e lo trovi intento a creare una nuova serie di petardi , ma gli manca la polvere da sparo e ti chiede di andare a prenderla ma accanto a lui uno dei petardi si è acceso, cosa fai? \nGli porti la polvere da sparo e gli fai notare l'esplosivo (1) oppure ti lanci a spegnerlo (2)")
      S = input("Inserisci la tua scelta: ")
      while S not in ["1", "2"]:
            print("Scelta non valida. Riprova.")
            S = input("Inserisci la tua scelta: ")
    if S == "1":
      print("Gianfranco ti ignora dicendo che un petardo non può accendersi da solo e ti manda a prendere la polvere da sparo, al tuo ritorno non c'è più Gianfranco")
      print("Missione Fallita")
    else:
      print("Ti lanci e riesci a lanciarlo lontano da Gianfranco facendo completamente esplodere una mensola, lui rimane sbalordito ti ringrazia e ti regala una piccola fiamma di metallo")
      P = "fiamma"

print("Esci dal negozio e ti dirigi verso la tua ultima tappa di questa missione, Il Doungeon") 
print("Il nano ti augura buona foruna e ti lascia con il guardiano del doungeon")
print("Benvenuto nel doungeon delle creature terrene, guerriero. Per arrivare fino alla fine dovrai uccidere 3 delle entità presenti per poi uccidere il grande Thorn")
print("Buona fortuna, guerriero")

zombieU = False
scheletroU = False
golemU = False
not zombieU and not scheletroU and not golemU
print("Scegli un arma: Spada, Ascia, Piccone ")
arma = input("Inserisci il nome dell'arma: ")
while arma not in ["Spada", "Ascia", "Piccone", "Salame"]:
    print("Arma non valida. Riprova.")
    arma = input("Inserisci il nome dell'arma: ")

print("Quale entità vuoi attaccare? Zombie, Scheletro, Golem ")
entità = input("Inserisci il nome dell'entità: ")
while entità not in ["Zombie", "Scheletro", "Golem"]:
    print("Entità non valida. Riprova.")
    entità = input("Inserisci il nome dell'entità: ")

print("Quanti colpi vuoi dare all'entità? ")
colpi = input("Inserisci il numero di colpi: ")
while not colpi.isdigit():
    print("Input non valido. Riprova.")
    colpi = input("Inserisci il numero di colpi: ")
colpiD = int(colpi)

if arma == "Spada":
    danno = 10
if arma == "Ascia": 
    danno = 15
if arma == "Piccone":
   danno = 5
if arma == "Salame":
    danno = 10000000000

if entità == "Zombie":
   vita = 20
if entità == "Scheletro":
   vita = 30
if entità == "Golem":
   vita = 100

colpiN = vita/danno
print(arma + " infligge " + str(danno) + " danni")
print("L'entità ha " + str(vita) + " punti vita")

if colpiD >= colpiN:
   print("Hai ucciso l'entità")
   if entità == "Zombie":
     zombieU = True
     if entità == "Scheletro":
      scheletroU = True
      if entità == "Golem":
        golemU = True
      else:
       print("L'entità è ancora viva")

print("Nuova sfida")
print("Nuova sfida")