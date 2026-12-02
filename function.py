def mostra_libreria(libreria):
    print()
    if not libreria:
        print("la libreria è vuota")
        return
    for libro in libreria:
        print(f'{libro["titolo"]} - {libro["autore"]} ({libro["anno"]}) - numeri: {libro["numeri"]}')

def aggiungi_libro(libreria): #chiede titolo, autore e anno e chiama chiedi capitoli(), poi aggiunge il libro alla libreria
    titolo = input("inserisci il titolo: ").lower().title().strip()
    autore = input("inserisci l'autore: ").lower().title().strip()
    anno = input("inserisci l'anno: ").strip()
    numero = chiedi_capitoli()

    libreria.append({"titolo":titolo, "autore":autore, "anno":anno, "numeri":numero})
    print("libro aggiunto!")

def chiedi_capitoli():
    risposta = chiedi_si_no("é un volume unico?")
    numero = []
    if risposta == True:
        numero.append(1)
    else:
        modalita = chiedi_modalita("vuoi aggiungerli manualmente o in blocco?")
        if modalita == True:
            while True:
                num = input("Inserisci il numero o digita [stop]: ").strip()
                if num.lower() == "stop":
                    return numero
                if num.isdigit():
                    numero.append(int(num))
                else: print("inserisci un numero")
        else:
            while True:
                num = input("quanti numeri hai: ").strip()
                if num.isdigit() and int(num) > 0:
                    for i in range(int(num)):
                        numero.append(i + 1)
                    break
                print("inserisci un numero")
    return numero

def chiedi_si_no(domanda): #ritorna True per si Flase per no, chiede una domanda come parametro
    risposta = input(domanda + " [si/no]: ").lower().strip()
    while True:
        if risposta in ("si", "s"):
            return True
        elif risposta in ("no", "n"):
            return False
        else:
            risposta = input("inserisci risposta valida [si/no]: ")

def chiedi_modalita(domanda): #ritorna True per man False per bloc, chiede una domanda come parametro 
    risposta = input(domanda + " [man/bloc]: ").lower().strip()
    while True:
        if risposta in ("man","m"):
            return True
        elif risposta in ("bloc","b"):
            return False
        else:
            risposta = input("inserisci risposta valida [man/bloc]: ")

def rimuovi_libro(libreria):
    while True:
        titolo = input("quale libro vuoi rimuovere? altrimenti[annulla] ").lower().title().strip()
        if titolo == "Annulla":
            return
        else:
            for d in libreria:
                if d["titolo"] == titolo:
                    conferma = chiedi_si_no("vuoi davvero eliminare: " + d["titolo"])
                    if conferma == True:
                        libreria.remove(d)
                        return
                    else:
                        return
            print("titolo non trovato")

def seleziona_libro(libreria):
    while True:
            titolo = input("quale libro vuoi modificare? altrimenti[annulla] ").lower().title().strip()
            if titolo == "Annulla":
                return
            else:
                for d in libreria:
                    if d["titolo"] == titolo:
                        conferma = chiedi_si_no("vuoi davvero modificare: " + d["titolo"])
                        if conferma == True:
                            return d
                        else: 
                            return
                print("titolo non trovato")


def seleziona_modifica():
    while True:
        selezione = input("[titolo / autore / anno / numeri]\nCosa vuoi modificare? ").strip().lower()
        match selezione:
            case "titolo":
                return selezione
            case "autore":
                return selezione
            case "anno":
                return selezione
            case "numeri":
                return selezione
            case _:
                print("scelta non valida")

def modifica_libro(libreria):
    libro = seleziona_libro(libreria)
    if libro is None:   # l'utente ha annullato
        return
    tipo_modifica = seleziona_modifica()
    if tipo_modifica == "numeri":
        libro["numeri"] = chiedi_capitoli()
    elif tipo_modifica == "anno":
        libro[tipo_modifica] = input("inserisci il nuovo " + tipo_modifica + ": ").strip()
    else:
        libro[tipo_modifica] = input("inserisci il nuovo " + tipo_modifica + ": ").lower().strip().title()