---
name: conformita-prodotto-e-normativa
description: "Verifica della conformità di prodotto ed evoluzione normativa UE/Italia: Regolamento REACH, lista candidata ECHA SVHC (Art. 33 >0,1% p/p), banca dati SCIP, restrizioni Allegato XVII, RoHS, marcatura CE, MOCA, certificati EN 10204 (2.1/3.1), tracciabilità lotti e raccolta dichiarazioni/SDS fornitori con ricerca normativa live."
license: Proprietary
metadata:
  hermes:
    tags: [REACH, SVHC, ECHA, SCIP, RoHS, Marcatura CE, EN 10204, Conformità Prodotto, Normativa]
    related_skills: [auto-rilevamento-certificazioni, riferimento-norme-e-certificazioni-italia, scadenze-certificati-e-tarature, gestione-nc-e-capa]
---

# Conformità di prodotto ed evoluzione normativa (REACH, SVHC, RoHS, CE, EN 10204)

Le aziende manifatturiere e industriali (gomma, polimeri, metalli, meccanica, elettronica, componentistica ferroviaria/automotive/macchine) ricevono continuamente richieste clienti e capitolati su conformità chimica, sicurezza di prodotto e certificati di collaudo.

Prima di rispondere o preparare una dichiarazione, leggi dal Brain (`company_brain_knowledge` diretto e `company_documents_search` via `tool_call`) i prodotti aziendali, le mescole/materie prime, le schede tecniche e le dichiarazioni fornitori esistenti, e verifica eventuali anagrafiche articoli/fornitori su ERP o database aziendali.

## Regola ferrea anti-obsolescenza (verifica sempre online!)

**NON scrivere mai a memoria il numero di sostanze nella Candidate List ECHA SVHC, né elenchi statici di sostanze soggette a restrizione, esenzioni RoHS o edizioni di regolamenti UE.** La lista SVHC viene aggiornata periodicamente da ECHA (di norma due volte l'anno) e le restrizioni Allegato XVII REACH / RoHS / Regolamento Macchine evolvono continuamente.

Prima di redigere una verifica normativa o una bozza di dichiarazione REACH/SVHC/RoHS:
1. **Cerca online sulla fonte ufficiale** (`echa.europa.eu` Candidate List of SVHCs, `eur-lex.europa.eu`, Gazzetta Ufficiale UE/Italia) la **data dell'ultimo aggiornamento** e le ultime sostanze aggiunte pertinenti ai materiali dell'azienda (es. elastomeri/gomme, plastificanti, ritardanti di fiamma, metalli/trattamenti superficiali, adesivi, lubrificanti);
2. **Cita sempre data di verifica e fonte ufficiale** nella risposta e nella bozza di dichiarazione;
3. Se non hai accesso web nel momento della risposta, **dichiaralo esplicitamente** e non confermare la conformità all'ultima revisione ECHA senza verifica live.

## Framework operativo REACH, SVHC e SCIP

1. **Articolo 33 REACH (Reg. CE 1907/2006) — Obbligo di comunicazione sugli articoli:**
   - Verifica se un articolo (o componente di un oggetto complesso, applicando il principio **"once an article, always an article"** della Corte di Giustizia UE) contiene una sostanza della **ECHA Candidate List (SVHC)** in concentrazione superiore allo **0,1% peso/peso (p/p)**;
   - Se **> 0,1% p/p**: obbligo immediato di comunicare al cliente B2B il nome della sostanza e informazioni per uso sicuro (e risposta entro 45 giorni ai consumatori), più verifica obbligo di **notifica nella banca dati ECHA SCIP** (formato IUCLID) con trasmissione del codice SCIP lungo la filiera;
   - Se **<= 0,1% p/p** (o assente): la dichiarazione di assenza SVHC deve poggiare su **evidenza oggettiva della catena di fornitura** (dichiarazioni REACH/SVHC aggiornate dei fornitori di materie prime/mescole/trattamenti, Schede di Sicurezza SDS sezione 3, oppure rapporti di prova analitici di laboratorio). Mai emettere una dichiarazione "a fiducia" senza copertura fornitori!
2. **Allegato XIV (Autorizzazioni) e Allegato XVII (Restrizioni REACH):**
   - Controlla le restrizioni settoriali pertinenti ai prodotti dell'azienda (es. IPA/PAH in articoli in gomma/plastica, ftalati, piombo/cadmio/cromo VI, PFAS/microplastiche in evoluzione — sempre verificando live su ECHA/EUR-Lex).
3. **Matrice copertura fornitori e raccolta evidenze:**
   - Incrocia elenco articoli / famiglie materiali -> materie prime / mescole / trattamenti -> fornitori -> data ultima dichiarazione REACH/SVHC e revisione SDS ricevuta;
   - Inserisci nello scadenzario (`iso/scadenzario.csv`, categoria `conformita_prodotto`) il rinnovo annuale (o a ogni aggiornamento semestrale ECHA) delle dichiarazioni fornitori critici;
   - Prepara bozze di richiesta conformità REACH/SVHC/RoHS verso i fornitori mancanti (mai inviarle senza approvazione del responsabile).

## Altre conformità di prodotto e certificati di collaudo

- **RoHS (Direttiva 2011/65/UE e s.m.i.):** verifica restrizioni sostanze pericolose su componenti destinati ad apparecchiature elettriche/elettroniche (AEE) e scadenza eventuali esenzioni Allegato III/IV online.
- **Certificati di ispezione EN 10204 (2.1, 2.2, 3.1, 3.2):**
  - `2.1`: dichiarazione di conformità all'ordine senza risultati di prova;
  - `2.2`: dichiarazione con risultati di prove su controllo non specifico;
  - `3.1`: certificato di collaudo con prove specifiche sul lotto firmato dal rappresentante del controllo qualità del produttore indipendente dalla produzione (richiede tracciabilità lotto/colata/mescola e rapporti sala prove!);
  - `3.2`: convalida con ispettore designato dal cliente o ente terzo.
- **Marcatura CE / Regolamento Macchine / MOCA / normative di settore (es. ferroviario EN 45545 fuoco-fumi, automotive IMDS/GADSL):** raccogli requisiti del capitolato cliente, elenca i documenti necessari per il fascicolo tecnico (analisi rischi, rapporti prova, dichiarazione di conformità, manuale uso/manutenzione) e segnala chiaramente quali valutazioni tecniche o certificazioni spettano al progettista/laboratorio accreditato o ente notificato.

## Regola di approvazione

Ogni bozza di dichiarazione di conformità (REACH, SVHC, RoHS, EN 10204, CE) verso un cliente deve indicare: ragione sociale, codici articolo/lotto coperti, data e revisione della lista ECHA/norma verificata, elenco delle evidenze fornitori o prove di laboratorio a supporto, eventuali gap scoperti, e **deve essere firmata/approvata esplicitamente dal responsabile aziendale prima dell'invio**.
