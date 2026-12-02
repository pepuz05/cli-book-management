from storage import carica, salva
from function import aggiungi_libro, rimuovi_libro, modifica_libro, mostra_libreria

def main():
    libreria = carica()

    while True:
        print("\n--- MENU ---\n" \
            "[1] aggiungi libro\n" \
            "[2] rimuovi libro\n" \
            "[3] modifica libro\n" \
            "[4] mostra libreria\n" \
            "[0] esci\n")

        scelta = input("scegli: ").strip()

        match scelta:
            case "1":
                aggiungi_libro(libreria)
                salva(libreria)
            case "2":
                rimuovi_libro(libreria)
                salva(libreria)
            case "3":
                modifica_libro(libreria)
                salva(libreria)
            case "4":
                mostra_libreria(libreria)
            case "0":
                print("arrivederci!")
                break
            case _:
                print("scelta non valida")

if __name__ == "__main__":
    main()