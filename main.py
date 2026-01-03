import frazione as Fz

def chiedi_num():
    valido =False
    while not valido:
        try:
            numeratore = int(input("Inserisci il numeratore della frazione: "))
            valido = True
        except:
            print("Valore non valido. Riprova.")
    return numeratore

def chiedi_den():
    denominatore =0
    while denominatore ==0:
        try:
            denominatore = int(input("Inserisci il denominatore della frazione: "))
            if denominatore ==0:
                print("Il denominatore non può essere zero. Riprova.")
        except:
            print("Valore non valido. Riprova.")
    return denominatore

def visualizza_menu():
    print()
    print("Scegli l'operazione da eseguire:")
    print("1. Somma")
    print("2. Sottrazione")
    print("3. Moltiplicazione")
    print("4. Divisione")
    print("5. Calcola valore decimale")
    print("6. Semplifica frazione")
    print("0. Esci")
    scelta = input("Inserisci il numero corrispondente all'operazione: ")
    print()
    return scelta

SOMMA = 1
SOTTRAZIONE = 2
MOLTIPLICAZIONE = 3
DIVISIONE = 4
VALORE_DECIMALE = 5
SEMPLIFICA = 6
ESCI = 0

def main():
    n=chiedi_num()
    d=chiedi_den()
    frazione1= Fz.Frazione(n,d)
    while True:
        scelta = int(visualizza_menu())

        if scelta == VALORE_DECIMALE:
            print(f"Il valore decimale della frazione {frazione1} è {frazione1.calcola_val()}")
        elif scelta == SEMPLIFICA:
            frazione1= frazione1.semplifica()
            print(f"La frazione semplificata è: {frazione1}")
        elif scelta in [SOMMA, SOTTRAZIONE, MOLTIPLICAZIONE, DIVISIONE]:
            print("Inserisci la seconda frazione:")
            n2=chiedi_num()
            d2=chiedi_den()
            frazione2= Fz.Frazione(n2,d2)
            if scelta == SOMMA:
                risultato = frazione1.somma(frazione2)
                operazione = "+"
            elif scelta == SOTTRAZIONE:
                risultato = frazione1.sottrai(frazione2)
                operazione = "-"
            elif scelta == MOLTIPLICAZIONE:
                risultato = frazione1.moltiplica(frazione2)
                operazione = "*"
            elif scelta == DIVISIONE:
                try:
                    risultato = frazione1.dividi(frazione2)
                    operazione = "/"
                except ValueError as e:
                    print(e)
                    continue
            print(f"Il risultato di {frazione1} {operazione} {frazione2} è: {risultato}")
            frazione1 = risultato
        elif scelta == ESCI:
            print("Uscita dal programma.")
            break
        else:
            print("Scelta non valida. Riprova.")


main()
