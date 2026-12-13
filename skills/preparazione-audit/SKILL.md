---
name: preparazione-audit
description: Preparazione strutturata ad audit interni ed esterni (sorveglianza e rinnovo con ente certificatore) adattata dinamicamente alle norme realmente attive nel Brain. Prepara checklist per clausola, campionamento evidenze oggettive, verifica chiusura rilievi passati e gestione delle risposte a osservazioni e non conformità.
license: Proprietary
metadata:
  hermes:
    tags: [Audit, ISO, Sorveglianza, Rinnovo, Evidenze, Checklist]
    related_skills: [auto-rilevamento-certificazioni, riferimento-norme-e-certificazioni-italia, conformita-prodotto-e-normativa, gestione-nc-e-capa, controllo-documenti-e-riesame, scadenze-certificati-e-tarature]
---

# Preparazione audit interni ed esterni

Un audit di sorveglianza o di rinnovo si vince quattro settimane prima, non la
sera precedente. L'obiettivo è verificare in anticipo le evidenze reali che
l'auditor campionerà.

Parti sempre dalla mappa del contesto aziendale e leggi dalla Conoscenza viva
del Brain (`company_brain_knowledge` diretto) le norme effettivamente
certificate, il campo di applicazione, le sedi, l'ente certificatore, la data
del prossimo audit e i referenti di processo. Controlla eventuali convenzioni di
archiviazione delle cartelle audit nelle **Skill aziendali** (o salvale con
`save_company_skill` se le scopri per la prima volta).

## Verifica preliminare obbligatoria (T-30 giorni)

1. **Rilievi dell'audit precedente**: cerca nel Brain (`company_documents_search`)
   l'ultimo rapporto di audit e controlla ogni NC Maggiore, NC Minore e
   Osservazione. L'auditor parte sempre da lì: verifica che esista sia la prova
   di attuazione sia la prova di efficacia.
2. **Audit interno completo e indipendente**: verifica che l'audit interno del
   ciclo in corso sia stato svolto su tutti i processi in perimetro da auditor
   qualificato (indipendente dal processo verificato) e che il rapporto sia
   firmato.
3. **Riesame della Direzione**: controlla che il verbale copra tutti gli input
   e gli output previsti dalla clausola 9.3 delle norme attive e che gli
   obiettivi dell'anno abbiano indicatori aggiornati.
4. **Scadenze critiche**: lancia `scripts/scadenzario_iso.py` (dalla skill
   `scadenze-certificati-e-tarature`) per eliminare qualsiasi certificato di
   taratura, verifica periodica o attestato formativo scaduto.

## Checklist di campionamento per struttura HLS (clausole 4-10)

Adatta dinamicamente i controlli alle sole norme realmente presenti nel Brain
e crea la cartella operativa evidenze in `iso/audit/<anno>-<tipo>/`:

- **Clausola 4 (Contesto e parti interessate)**: analisi contesto aggiornata,
  requisiti parti interessate, campo di applicazione coerente con visura e
  certificato.
- **Clausola 5 (Leadership)**: politica datata, firmata, diffusa e nota ai
  lavoratori; organigramma e deleghe/nomine pertinenti alle norme attive
  (RSPP, RLS, addetti emergenze, comitato guida UNI/PdR 125, referente
  sicurezza informazioni ISO 27001).
- **Clausola 6 (Pianificazione)**: matrice rischi e opportunità aggiornata;
  documenti specifici delle norme possedute (es. analisi aspetti ambientali e
  conformità normativa per 14001; DVR e valutazione rischi per 45001; SoA e
  piano trattamento rischi per 27001); obiettivi misurabili e avanzamento.
- **Clausola 7 (Supporto)**: matrice competenze e piano formazione con
  attestati e valutazione efficacia; tarature strumenti di misura con
  riferibilità Accredia/SIT; documenti controllati privi di copie obsolete in
  reparto.
- **Clausola 8 (Attività operative)**: campiona 3-5 commesse o ordini recenti
  dall'inizio alla fine (riesame offerta/contratto, pianificazione,
  approvvigionamento e qualifica fornitori, controlli in accettazione/processo/
  finale, gestione modifiche, prove di emergenza se applicabili, controlli IT e
  backup per 27001, fascicoli tecnici/WPS/certificati 3.1/DoP se l'azienda ha
  certificazioni di prodotto come EN 1090/PED/CE).
- **Clausola 9 (Valutazione prestazioni)**: KPI di processo, soddisfazione
  cliente, monitoraggi ambientali/rifiuti (se 14001), indici infortunistici e
  quasi-infortuni (se 45001), audit interno e Riesame Direzione.
- **Clausola 10 (Miglioramento)**: registro NC/CAPA aggiornato con analisi
  cause radice e prove di efficacia.

## Durante e dopo l'audit

- Prepara una **scheda di orientamento per i referenti di reparto** (1 pagina)
  con: agenda dell'auditor, documenti già pronti e dove trovarli, regola d'oro
  ("rispondi solo a ciò che viene chiesto, con dati ed evidenze reali").
- Dopo l'audit, se l'ente emette rilievi (NC o osservazioni), apri subito il
  piano di risposta in `iso/audit/<anno>-<tipo>/risposta-rilievi.md` con causa
  radice, correzione, azione correttiva, evidenza e scadenza di invio all'ente,
  e sottoponilo alla persona responsabile prima di spedire qualsiasi cosa.
- Quando dall'audit emerge una convenzione stabile di raccolta evidenze per
  questa azienda, salvala nelle **Skill aziendali** (`save_company_skill` via
  `tool_call`).
