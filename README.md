# SupportFlow AI

Mini sistema multi-agente didattico per il customer support, costruito durante il percorso sugli agenti AI di Hugging Face.

Il progetto mostra come un orchestratore possa classificare una richiesta, scegliere l'agente specializzato corretto, usare tool deterministici, rispondere citando le fonti FAQ e passare i casi delicati a un operatore umano.

## Architettura

```text
Richiesta cliente
      |
      v
Agente di triage
(categoria, priorità, umore)
      |
      +--> Agente RAG/FAQ --------> risposta con fonte
      |
      +--> Agente operativo ------> tracking pacchi / disponibilità prodotti
      |
      +--> Nessun agente adatto --> informazioni insufficienti
      |
      v
Agente di risposta/escalation
      |
      +--> risposta al cliente
      +--> passaggio a operatore umano
```

## Funzionalità

- Triage per categoria, priorità e umore.
- Ricerca FAQ con sinonimi e citazione della fonte.
- Controllo stato pacchi tramite numero di tracking.
- Controllo disponibilità prodotti tramite SKU.
- Distinzione tra prodotto non trovato e prodotto non disponibile.
- Richiesta dei dati mancanti invece di inventarli.
- Escalation a operatore umano per casi urgenti o clienti arrabbiati.
- Trace JSONL con richiesta, triage, risultato, risposta finale e durata.
- Batteria di 10 test automatici su casi normali e casi limite.

## Struttura

```text
supportflow-ai/
├── README.md
├── examples/
│   └── richieste.txt
├── src/
│   └── supportflow.py
└── tests/
    └── test_supportflow.py
```

## Esecuzione

Richiede Python 3.10 o superiore. Non servono dipendenze esterne per la versione didattica deterministica.

```bash
python src/supportflow.py "Dov'è il pacco ABC123?"
python src/supportflow.py "Posso rimandare indietro un prodotto?"
python src/supportflow.py "Il pacco CAT456 risulta consegnato, ma non ho ricevuto nulla e sono arrabbiato"
```

Ogni esecuzione aggiunge una trace a `supportflow_trace.jsonl` nella cartella corrente.

## Test

```bash
python tests/test_supportflow.py
```

Risultato atteso:

```text
Risultato: 10/10 test superati
```

## Limiti e prossimi passi

Questa è una versione didattica: FAQ, pacchi e magazzino sono dati fittizi e la ricerca usa sinonimi scritti nel codice, non embedding veri.

Evoluzioni naturali:

- sostituire la ricerca FAQ con embedding e indice vettoriale;
- collegare tracking e magazzino a API reali;
- usare un LLM con tool calling per triage e risposta;
- aggiungere valutazione automatica su un dataset più ampio;
- esporre il sistema tramite API FastAPI e interfaccia web.

## Nota

Progetto personale di apprendimento e portfolio. Non è un sistema customer support di produzione e non usa dati reali di clienti.
