---
name: scadenze-certificati-e-tarature
description: "Monitoraggio deterministico di tutte le scadenze di conformità e certificazione di una PMI italiana: certificati in perimetro nel Brain, audit di sorveglianza, tarature strumenti di misura, verifiche periodiche attrezzature (INAIL/ASL/organismi abilitati) e formazione obbligatoria D.Lgs. 81/08 tramite scripts/scadenzario_iso.py con semaforo scaduto, rosso (<=30gg) e giallo (<=60gg)."
license: Proprietary
metadata:
  hermes:
    tags: [Scadenzario, Tarature, Certificati, D.Lgs. 81/08, Verifiche Periodiche, ISO]
    related_skills: [auto-rilevamento-certificazioni, riferimento-norme-e-certificazioni-italia, conformita-prodotto-e-normativa, preparazione-audit, gestione-nc-e-capa, controllo-documenti-e-riesame]
---

# Scadenze certificati, tarature, verifiche e formazione

Uno strumento di misura con taratura scaduta durante una produzione controllata,
un carrello elevatore senza verifica periodica o un attestato antincendio/primo
soccorso scaduto producono subito una Non Conformità Maggiore (o sanzioni
ispettive). Usa sempre il calcolo deterministico.

Prima di eseguire lo scadenzario, verifica nella Conoscenza viva del Brain
(`company_brain_knowledge` diretto) il perimetro reale di certificati e
sedi e le soglie di preavviso concordate dall'azienda.

## Categorie presidiate in `iso/scadenzario.csv`

Tieni un unico scadenzario operativo strutturato in `iso/scadenzario.csv` (o
sincronizzalo dai fogli aziendali, MaintainX o SafetyCulture usando le
eventuali **Skill aziendali** di esportazione) coprendo le categorie pertinenti
all'azienda:

- `certificato`: certificati effettivamente attivi per l'azienda (ISO 9001/14001/45001/37001/39001/50001/30415/27001, SA8000, UNI/PdR 125 inclusa rivalutazione biennale KPI, Attestazione SOA inclusa verifica triennale e rinnovo quinquennale, ISO 3834, EN 1090 FPC, F-GAS impresa, Rating di Legalità);
- `patentino_qualifica`: patentini saldatori ISO 9606 (inclusa conferma semestrale continuità), patentini F-GAS tecnici, qualifiche CND ISO 9712, abilitazioni attrezzature;
- `conformita_prodotto`: rinnovo dichiarazioni REACH/SVHC/RoHS fornitori, aggiornamento SDS materie prime, scadenze rapporti di prova o certificazioni di prodotto;
- `audit`: visite di sorveglianza annuale, rinnovo triennale, audit interni
  pianificati;
- `taratura`: strumenti di misura e collaudo con matricola e laboratorio
  (interno o accreditato Accredia/LAT);
- `verifica_attrezzatura`: verifiche periodiche obbligatorie (impianti di messa
  a terra DPR 462/01, attrezzature di sollevamento Allegato VII D.Lgs. 81/08,
  recipienti in pressione PED, presidi antincendio semestrali);
- `formazione_81_08`: formazione generale/specifica lavoratori, dirigenti,
  preposti (aggiornamento biennale), RSPP, RLS, addetti primo soccorso (3 anni),
  addetti antincendio (5 anni), abilitazioni attrezzature (carrelli, gru, PLE,
  lavori in quota/spazi confinati), visite mediche di idoneità (solo data
  scadenza idoneità, mai diagnosi o dati sanitari).

## Esecuzione dello script deterministico

Formato colonne di `iso/scadenzario.csv`:
`categoria,elemento,codice_matricola,responsabile,ente_fornitore,data_scadenza,note`

Esegui:
```bash
python3 scripts/scadenzario_iso.py \
  --file iso/scadenzario.csv \
  --soglia-rosso 30 \
  --soglia-giallo 60
```

Puoi filtrare per categoria (`--categoria taratura`) o fissare una data di
riferimento (`--data-riferimento YYYY-MM-DD`).

Regole semaforo dello script:
- **SCADUTO** (`giorni < 0`): intervento immediato. Per strumenti di misura
  scaduti: segnalare subito di metterli **fuori servizio** e valutare l'impatto
  sulle misure effettuate dalla data di scadenza (clausola 7.1.5.2 ISO 9001).
- **ROSSO** (`0 <= giorni <= 30`): prenotare subito ente, laboratorio o corso e
  confermare la data in calendario.
- **GIALLO** (`31 <= giorni <= 60`): richiedere preventivo/disponibilità e
  pianificare l'intervento.
- **OK** (`giorni > 60`): sotto controllo.

## Regole di riservatezza sulla formazione e sorveglianza sanitaria

Nello scadenzario della sorveglianza sanitaria annota **esclusivamente**
ruolo/nominativo (o codice dipendente) e data di prossima visita/scadenza
idoneità. Non trascrivere mai patologie, prescrizioni cliniche o dati sanitari
del medico competente né in `iso/` né in pagine del Brain.

Quando l'azienda approva nuove soglie di preavviso o un formato aziendale di
scadenzario, aggiornali nella Conoscenza viva o nelle **Skill aziendali**.
