"""SupportFlow AI: mini sistema multi-agente didattico.

Ogni agente è una funzione specializzata. L'orchestratore decide
quale agente chiamare in base al triage.
"""

import re
import sys
import json
import time
from datetime import datetime, timezone


FAQ = [
    ("FAQ resi", "I resi sono gratuiti entro 30 giorni dalla consegna.", ("reso", "rimandare indietro", "restituire")),
    ("FAQ spedizioni", "La spedizione standard richiede 2-4 giorni lavorativi.", ("spedizione", "spedizioni", "consegna")),
    ("FAQ garanzia", "La garanzia standard dura 24 mesi.", ("garanzia",)),
    ("FAQ pagamenti", "Accettiamo carte di credito, PayPal e bonifico.", ("pagamento", "pagare", "paypal")),
]

PACCHI = {
    "ABC123": "Pacco in consegna oggi",
    "XYZ789": "Pacco arrivato al centro di smistamento",
    "CAT456": "Pacco consegnato ieri",
}


def agente_triage(richiesta: str) -> dict:
    testo = richiesta.lower()
    if any(p in testo for p in ("pacco", "pacchi", "tracking")) or re.search(r"\b[a-z]{3}\d{3}\b", testo):
        categoria = "spedizione"
    elif any(p in testo for p in ("reso", "garanzia", "pagamento", "pagare", "paypal", "spedizione", "spedizioni", "rimandare indietro")):
        categoria = "faq"
    elif any(p in testo for p in ("prodotto", "disponibile", "magazzino")):
        categoria = "prodotto"
    else:
        categoria = "altro"

    priorita = "alta" if any(p in testo for p in ("arrabbiato", "urgente", "reclamo", "non ho ricevuto nulla")) else "bassa"
    umore = "negativo" if priorita == "alta" else "neutro"
    return {"categoria": categoria, "priorita": priorita, "umore": umore}


def agente_rag(richiesta: str) -> str:
    testo = richiesta.lower()
    for fonte, risposta, parole in FAQ:
        if any(parola in testo for parola in parole):
            return f"{risposta} (fonte: {fonte})"
    return "Non ho informazioni sufficienti nei documenti."


MAGAZZINO = {
    "SCARPE-ROSSE-42": "Prodotto disponibile: 3 pezzi in magazzino",
    "SCARPE-NERE-43": "Prodotto non disponibile",
    "ZAINO-BLU": "Prodotto disponibile: 8 pezzi in magazzino",
}


def agente_operativo(richiesta: str) -> str:
    sku = re.search(r"\b[A-Za-z]+(?:-[A-Za-z0-9]+)+\b", richiesta)
    if sku:
        return MAGAZZINO.get(sku.group(0).upper(), "Prodotto non trovato")
    if any(p in richiesta.lower() for p in ("prodotto", "disponibile", "magazzino")):
        return "Per controllare la disponibilità mi serve il codice SKU del prodotto."
    codici = [c.upper() for c in re.findall(r"\b[A-Za-z]{3}\d{3}\b", richiesta)]
    if not codici:
        return "Per controllare la spedizione mi serve il numero di tracking."
    return "; ".join(f"{c}: {PACCHI.get(c, 'Numero di tracking non trovato')}" for c in codici)


def agente_risposta(triage: dict, risultato: str) -> str:
    if triage["priorita"] == "alta":
        return f"Passo la richiesta a un operatore umano. Controllo effettuato: {risultato}"
    return risultato


def orchestratore(richiesta: str) -> str:
    inizio = time.perf_counter()
    triage = agente_triage(richiesta)
    print(f"[triage] {triage}")

    if triage["categoria"] in ("spedizione", "prodotto"):
        risultato = agente_operativo(richiesta)
        print("[operativo] controllo pacco completato")
    elif triage["categoria"] == "faq":
        risultato = agente_rag(richiesta)
        print("[rag] ricerca nei documenti completata")
    else:
        risultato = "Non ho informazioni sufficienti per rispondere."
        print("[orchestratore] nessun agente adatto trovato")

    risposta = agente_risposta(triage, risultato)
    trace = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "richiesta": richiesta,
        "triage": triage,
        "risultato_agente": risultato,
        "risposta_finale": risposta,
        "durata_secondi": round(time.perf_counter() - inizio, 4),
    }
    with open ("supportflow_trace.jsonl", "a", encoding="utf-8") as file:
        file.write(json.dumps(trace, ensure_ascii=False) + "\n")
    
    return risposta

    


def main() -> None:
    richiesta = " ".join(sys.argv[1:]).strip() or input("Richiesta: ").strip()
    print("\nRISPOSTA:")
    print(orchestratore(richiesta))


if __name__ == "__main__":
    main()
