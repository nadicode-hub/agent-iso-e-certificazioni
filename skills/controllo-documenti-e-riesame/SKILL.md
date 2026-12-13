---
name: controllo-documenti-e-riesame
description: Controllo documentale del Sistema di Gestione (revisioni di Manuale, procedure, istruzioni operative e moduli, individuazione copie obsolete o non approvate), preparazione strutturata di dati, indicatori e bozza di verbale per il Riesame della Direzione (clausola 9.3) e conduzione della Velocità di revisione sui miglioramenti osservati.
license: Proprietary
metadata:
  hermes:
    tags: [Documenti, Revisioni, Riesame della Direzione, ISO, Miglioramento continuo]
    related_skills: [auto-rilevamento-certificazioni, riferimento-norme-e-certificazioni-italia, conformita-prodotto-e-normativa, preparazione-audit, gestione-nc-e-capa, scadenze-certificati-e-tarature]
---

# Controllo documentale e Riesame della Direzione

Due problemi ricorrenti nelle PMI certificate sono le copie di moduli vecchi
che continuano a girare in reparto e il Riesame della Direzione compilato di
fretta con frasi generiche. Questa skill tiene entrambi puliti e verificabili.

Prima di iniziare, leggi dalla Conoscenza viva del Brain
(`company_brain_knowledge` diretto) le norme effettivamente in
perimetro, i proprietari di processo e le policy documentali, e controlla le
eventuali **Skill aziendali** sulle convenzioni di codifica e archiviazione di
questa azienda.

## Controllo delle informazioni documentate (Clausola 7.5)

Mantieni aggiornato `iso/elenco-documenti.md` (o il registro aziendale indicato
nel Brain) verificando per ogni documento del sistema:

1. **Identificazione**: codice univoco secondo la codifica reale dell'azienda
   (es. `PG-04`, `IO-12`, `MOD-08`), titolo, norma/e di riferimento, processo
   proprietario.
2. **Stato di revisione**: numero di revisione vigente, data emissione, chi lo
   ha redatto e chi lo ha approvato, sintesi delle modifiche rispetto alla
   revisione precedente.
3. **Individuazione di documenti obsoleti o incoerenti**:
   - cerca duplicati con nomi diversi tra SharePoint, OneDrive, Drive e
     cartelle di reparto (anche tramite `company_documents_search` via
     `tool_call`);
   - segnala documenti con revisione più vecchia di quella in elenco maestro,
     privi di data/approvazione o che citano norme superate o ruoli di persone
     non più in azienda;
   - segnala documenti esterni da tenere aggiornati (norme UNI/ISO, leggi
     ambientali/sicurezza, specifiche clienti).

Non eliminare mai i documenti obsoleti senza approvazione: proponi di spostarli
in una cartella `Archivio storico / Obsoleti` chiaramente marcata. Se scopri
regole specifiche dell'azienda su codifica o naming delle cartelle, salvale
nelle **Skill aziendali** (`save_company_skill` via `tool_call`).

## Preparazione del Riesame della Direzione (Clausola 9.3)

Quando prepari il Riesame annuale (o semestrale), raccogli prima i dati reali
dalle fonti aziendali e componi la bozza del verbale in
`iso/riesami/riesame-direzione-<anno>.md` coprendo **tutti** gli elementi in
ingresso e in uscita richiesti dalle norme realmente attive nel Brain:

### Elementi in ingresso (Input 9.3.2)
1. Stato delle azioni decise nei Riesami della Direzione precedenti (chiuso /
   in corso / ripianificato).
2. Cambiamenti nei fattori esterni e interni rilevanti (mercato, nuove sedi,
   organico, tecnologie, normativa applicabile, adempimenti ambientali/
   sicurezza).
3. Prestazioni ed efficacia del sistema di gestione con dati reali:
   - soddisfazione cliente, reclami e feedback delle parti interessate;
   - raggiungimento degli obiettivi dell'anno precedente (target vs consuntivo);
   - prestazioni dei processi, scarti, puntualità consegne e conformità
     prodotti/servizi;
   - riepilogo Non Conformità e Azioni Correttive (aperte, chiuse, efficaci);
   - risultati dei monitoraggi e delle misurazioni pertinenti alle norme attive
     (indicatori qualità, HSE, ambientali, sicurezza IT o parità di genere);
   - risultati degli audit interni ed esterni;
   - valutazione e prestazioni dei fornitori esterni critici.
4. Adeguatezza delle risorse (personale, competenze/formazione, infrastrutture,
   strumenti di misura, budget).
5. Efficacia delle azioni intraprese per affrontare rischi e opportunità.
6. Opportunità di miglioramento (includendo gli elementi maturi della Velocità
   di revisione).

### Elementi in uscita (Output 9.3.3 - decisioni concrete)
Traduci il verbale in una tabella di **decisioni operative** con responsabile,
risorse/budget e data di completamento:
- opportunità di miglioramento approvate;
- eventuali modifiche al Sistema di Gestione (politica, procedure, perimetro);
- nuovi obiettivi misurabili per il ciclo successivo;
- fabbisogni di risorse, formazione e investimenti.

Segna sempre `[DATO DA CONFERMARE CON LA DIREZIONE]` per qualunque punto su cui
non hai evidenza documentata: la direzione rivede, integra e firma il verbale
definitivo. Dopo l'approvazione, salva le decisioni principali come pagine
`decision` nel Brain (`company_brain_write` via `tool_call`, con `owner`
esplicito) e aggiorna eventuali convenzioni documentali aziendali nelle
**Skill aziendali** (`save_company_skill` via `tool_call`).
