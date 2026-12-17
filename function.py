def mostra_libreria(libreria):
    if vuota(libreria):
            return
    print()
    for libro in libreria:
        print(f'{libro["titolo"]} - {libro["autore"]} ({libro["anno"]}) - volume: {libro["volume"]}')

def aggiungi_libro(libreria): #chiede titolo, autore e anno e chiama chiedi capitoli(), poi aggiunge il libro alla libreria
    titolo = input("inserisci il titolo: ").lower().title().strip()
    autore = input("inserisci l'autore: ").lower().title().strip()
    anno = chiedi_anno("inserisci l'anno: ")
    numero = chiedi_capitoli(True)

    libreria.append({"titolo":titolo, "autore":autore, "anno":anno, "volume":numero})
    print("libro aggiunto!")

def chiedi_anno(domanda):
    while True:
        data = input(domanda).strip()
        if data.isdigit():
            if int(data) <= 2027 and int(data) > 0:
                return data
        print("inserisci una data valida")

def chiedi_int(domanda):
    while True:
        num = input(domanda).strip()
        if num.isdigit():
                return int(num)
        print("inserisci una numero")

def chiedi_capitoli(verifica):
    if verifica:
        risposta = chiedi_si_no("é un volume unico?")
        if risposta == True:
            volume = 1
        else:
            volume = chiedi_int("inserisci il numero del volume:  ")
        return volume
    volume = chiedi_int("inserisci il numero del volume:  ")
    return volume

def chiedi_si_no(domanda): #ritorna True per si Flase per no, chiede una domanda come parametro
    risposta = input(domanda + " [si/no]: ").lower().strip()
    while True:
        if risposta in ("si", "s"):
            return True
        elif risposta in ("no", "n"):
            return False
        else:
            risposta = input("inserisci risposta valida [si/no]: ")

def rimuovi_libro(libreria):
    if vuota(libreria):
            return
    libro = seleziona_volume(libreria,seleziona_titolo(libreria))
    if libro is None:   
            return
    libreria.remove(libro)
    
def seleziona_titolo(libreria):
    while True:
            titolo = input("Indica il titolo del libro: altrimenti[annulla] ").lower().title().strip()
            if titolo == "Annulla":
                return
            else:
                for d in libreria:
                    if d["titolo"] == titolo:
                        conferma = chiedi_si_no(d["titolo"] + " é il libro giusto?")
                        if conferma == True:
                            return d["titolo"]
                        else: 
                            return
                print("titolo non trovato")

def controlla_volume(domanda, check):
    while True:
        num = input(domanda).strip()
        if num.isdigit() and int(num) in check:
                return int(num)
        print("non possiedi quel volume, riprova")

def seleziona_volume(libreria,titolo):
    if titolo is None:
        return
    check = []
    for libro in libreria:
        if libro["titolo"] == titolo:
            check.append(libro["volume"])
    if len(check) != 1:
        numero = controlla_volume("seleziona il volume" + str(check) + ": ", check)
        for libro in libreria:
            if libro["titolo"] == titolo and libro["volume"] == numero:
                return libro
    else:
        for libro in libreria:
            if libro["titolo"] == titolo and libro["volume"] == check[0]:
                return libro
    
def seleziona_modifica():
    while True:
        selezione = input("\n[0] titolo\n[1] autore\n[2] anno\n[3] volume \nCosa vuoi modificare: ").strip().lower()
        match selezione:
            case "0":
                return "titolo"
            case "1":
                return "autore"
            case "2":
                return "anno"
            case "3":
                return "volume"
            case _:
                print("scelta non valida")

def modifica_libro(libreria):
    if vuota(libreria):
            return
    libro = seleziona_volume(libreria,seleziona_titolo(libreria))
    if libro is None:   
        return
    tipo_modifica = seleziona_modifica()
    if tipo_modifica == "numeri":
        libro["volume"] = chiedi_capitoli(False)
    elif tipo_modifica == "anno":
        libro[tipo_modifica] = chiedi_anno("inserisci il nuovo anno: ")
    else:
        libro[tipo_modifica] = input("inserisci il nuovo " + tipo_modifica + ": ").lower().strip().title()

def vuota(libreria):
    if len(libreria) == 0:
        print("\nLa libreria é vuota")
        return True
    else:
        return False