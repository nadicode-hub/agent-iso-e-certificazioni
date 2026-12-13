---
name: gestione-nc-e-capa
description: "Gestione completa di Non Conformità (interne, fornitori, clienti, da audit) e Azioni Correttive e Preventive (CAPA): contenimento immediato, analisi cause radice (5 Perché e diagramma di Ishikawa), piano d'azione con responsabile e scadenza, e chiusura vincolata alla verifica oggettiva di efficacia."
license: Proprietary
metadata:
  hermes:
    tags: [Non Conformità, CAPA, Cause Radice, 5 Perché, Qualità, ISO]
    related_skills: [auto-rilevamento-certificazioni, riferimento-norme-e-certificazioni-italia, conformita-prodotto-e-normativa, preparazione-audit, controllo-documenti-e-riesame]
---

# Gestione Non Conformità (NC) e Azioni Correttive (CAPA)

Una Non Conformità gestita bene impedisce che il problema torni. Una NC chiusa
con "richiamato l'operatore" o senza verifica di efficacia è un rilievo sicuro
al prossimo audit dell'ente certificatore.

Prima di classificare una NC, consulta la Conoscenza viva del Brain (`company_brain_knowledge` diretto) per allinearti alle norme
realmente attive in azienda, ai responsabili di processo e all'eventuale
registro aziendale condiviso (altrimenti aggiorna `iso/registro-nc.md`).

## Classificazione iniziale della NC

Per ogni NC assegna un codice univoco (`NC-AAAA-NNN` o secondo la codifica
aziendale nelle **Skill aziendali**), data apertura, origine e gravità:

- **Origine**: Interna (produzione/servizio/sicurezza), Fornitore, Reclamo
  cliente, Audit interno, Audit ente certificatore (Maggiore / Minore /
  Osservazione).
- **Norma / Clausola di riferimento** tra quelle realmente attive nel Brain
  (es. ISO 9001 § 8.7 prodotto non conforme, ISO 45001 § 10.2 incidente/mancato
  infortunio, ISO 27001 § A.5.24 incidente di sicurezza).
- **Descrizione fattuale**: cosa è successo, lotto/commessa/reparto, quantità
  coinvolta, evidenza oggettiva (foto, DDT, email cliente, verbale).

## Flusso operativo in 5 passaggi (senza scorciatoie)

### 1. Trattamento / Contenimento immediato (entro 24-48 ore)
Separa sempre il **contenimento** (fermare il danno subito: segregazione lotto,
sostituzione al cliente, ripristino servizio, messa in sicurezza) dall'**azione
correttiva** (eliminare la causa radice). Registra cosa è stato fatto sul lotto
o sul servizio e chi ha autorizzato l'eventuale concessione.

### 2. Analisi delle cause radice (Root Cause Analysis)
Non fermarti mai al sintomo ("errore umano" o "svista"). Guida il referente
con:

- **Metodo dei 5 Perché**: scendi fino alla causa di sistema (procedura assente
  o ambigua, controllo mancante, strumento non tarato, fornitore non
  qualificato, formazione incompleta, passaggio di consegne non tracciato);
- **Diagramma di Ishikawa (6M)** per problemi ricorrenti o complessi: Macchine,
  Materiali, Metodi, Manodopera, Misurazioni, Ambiente (Milieu).

### 3. Piano di Azione Correttiva (AC / CAPA)
Ogni azione deve avere quattro campi obbligatori:

- **Cosa cambia nel processo** (modifica istruzione, checklist di controllo,
  blocco gestionale, riqualifica fornitore, affiancamento documentato);
- **Responsabile nominativo** (una sola persona, non "ufficio tecnico");
- **Data target** realistica (per NC da ente certificatore, coerente con i
  termini del piano concordato con l'auditor, di solito 30-90 giorni);
- **Valutazione di estensione**: lo stesso rischio esiste in altri reparti,
  commesse o sedi? Serve aggiornare la valutazione rischi e opportunità
  (cl. 6.1)?

### 4. Attuazione e raccolta evidenze
Annota l'avanzamento e allega o linka la prova reale dell'attuazione (nuova
revisione della procedura, registro di formazione firmato, ordine fornitore
aggiornato, foto della modifica in reparto).

### 5. Verifica di efficacia e chiusura (regola ferrea)
**Non chiudere mai una AC il giorno stesso in cui è stata attuata.** Fissa una
finestra di verifica (es. dopo 30-60 giorni o dopo N commesse/lotti) e chiudi
la NC solo quando esiste una **prova oggettiva** che il problema non si è
ripresentato (es. zero scarti sullo stesso difetto nei lotti successivi, audit
di follow-up positivo, esito ispezione conforme). Se il problema ricompare,
riapri l'analisi cause radice.

Quando un'azione correttiva diventa un nuovo controllo permanente di processo, aggiorna la pagina `process` o `policy` condivisa nel Brain dopo conferma del responsabile (e le eventuali meccaniche tecniche nelle **Skill aziendali**).
