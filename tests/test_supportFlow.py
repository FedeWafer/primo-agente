"""Dieci test automatici per SupportFlow AI."""

import contextlib
import importlib
import io


try:
    modulo = importlib.import_module("supportFlow")
except ModuleNotFoundError:
    modulo = importlib.import_module("supportflow_multi")


CASI = [
    ("Dov'è il pacco ABC123?", "in consegna oggi"),
    ("Dov'è il mio pacco?", "numero di tracking"),
    ("Dov'è il pacco XXX999?", "non trovato"),
    ("Controlla ABC123 e XYZ789", "centro di smistamento"),
    ("Posso rimandare indietro un prodotto?", "30 giorni"),
    ("Quanto dura la garanzia?", "24 mesi"),
    ("Posso pagare con PayPal?", "PayPal"),
    ("Posso cambiare l'indirizzo dopo aver ordinato?", "informazioni sufficienti"),
    ("Il prodotto SCARPE-VERDI-44 è disponibile?", "Prodotto non trovato"),
    ("Il pacco CAT456 risulta consegnato, ma non ho ricevuto nulla e sono arrabbiato", "operatore umano"),
]


def esegui(richiesta: str) -> str:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        risultato = modulo.orchestratore(richiesta)
    return f"{buffer.getvalue()}\n{risultato}"


def main() -> None:
    superati = 0
    for numero, (richiesta, atteso) in enumerate(CASI, start=1):
        output = esegui(richiesta)
        ok = atteso.lower() in output.lower()
        superati += ok
        print(f"{'OK' if ok else 'FAIL'} {numero}: {richiesta}")
        if not ok:
            print(f"   atteso: {atteso}")
            print(f"   ottenuto: {output.strip()}")
    print(f"\nRisultato: {superati}/{len(CASI)} test superati")


if __name__ == "__main__":
    main()
