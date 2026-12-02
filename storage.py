import json
import os

FILE_SALVATAGGIO = "libri.json"

def carica(default=None):
    if os.path.exists(FILE_SALVATAGGIO):
        try:
            with open(FILE_SALVATAGGIO, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return default if default is not None else [] 

def salva(dati):
    tmp = FILE_SALVATAGGIO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dati, f, ensure_ascii=False, indent=4)
    os.replace(tmp, FILE_SALVATAGGIO)