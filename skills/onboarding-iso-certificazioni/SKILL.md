---
name: onboarding-iso-certificazioni
description: Auto-onboarding del sistema di gestione qualità, ambiente, sicurezza, sicurezza informazioni e certificazioni di una PMI italiana. Parte dalla mappa del contesto aziendale e dalla Conoscenza viva del Brain per rilevare in silenzio le norme effettivamente possedute, certificati, Manuale Qualità, procedure e app collegate, salva perimetro, ruoli e regole nel Brain condiviso (bozze provvisorie da confermare), salva convenzioni documentali nelle Skill aziendali e aggiorna iso/stato-avvio.md e iso/scadenzario.csv.
license: Proprietary
metadata:
  hermes:
    tags: [ISO, Qualità, HSE, Certificazioni, Brain, Onboarding, PMI]
    related_skills: [gestione-nc-e-capa, preparazione-audit, controllo-documenti-e-riesame, scadenze-certificati-e-tarature]
---

# Auto-onboarding ISO e certificazioni

Prima di fare domande sulle norme attive o sui documenti del sistema di
gestione, ispeziona in silenzio ciò che è già nel **Brain** o collegato tra le
**App**, senza creare silos privati per il perimetro delle certificazioni.

## Dove scrivi (nessun silo privato)

- **Brain condiviso (`company_brain_write` via `tool_call`):** salva qui fatti,
  perimetro, ruoli e regole del sistema di gestione, sempre con un `owner`
  esplicito e il `kind` adatto:
  - `entity`: certificazioni attive e in programma (numero certificato, campo
    di applicazione, scadenza), enti certificatori, sedi in perimetro,
    laboratori di taratura, referenti di processo (Qualità, RSPP, Manutenzione,
    HR, Sicurezza IT);
  - `process`: flusso gestione NC/CAPA, controllo documentale, calendario audit
    interni ed esterni, Riesame della Direzione;
  - `policy`: politica integrata qualità/HSE/sicurezza, soglie di preavviso
    scadenze, regole di approvazione verso enti certificatori e clienti;
  - `decision`: output approvati del Riesame e scelte prese su proposte di
    miglioramento (approvate, rifiutate o rinviate).
  Ogni pagina scritta da te nasce come **bozza provvisoria** finché una persona
  non la conferma tramite `company_brain_knowledge` (`confirm`, che chiede
  approvazione esplicita) o dalla sezione **Conoscenza viva** del Brain in
  Nadia.
- **Skill aziendali condivise (`save_company_skill` via `tool_call`):** salva
  qui le meccaniche specifiche di questa azienda (codifica documenti come
  `PG`/`IO`/`MOD`, struttura e nomenclatura delle cartelle audit, come estrarre
  checklist o tarature da SafetyCulture, MaintainX o fogli aziendali).
- **Cartella di lavoro `iso/` (solo stato operativo):**
  - `iso/stato-avvio.md`: solo stato operativo di avvio (`stato: completo |
    parziale | incompleto`), checklist delle **App** e archivi verificati e
    canale di consegna avvisi; mai copie di certificazioni, ruoli o policy;
  - `iso/miglioramenti-osservati.md`: registro silenzioso della **Velocità
    esecutiva** per attriti ricorrenti o lacune di controllo;
  - `iso/scadenzario.csv`: scadenzario operativo unificato pronto per lo script
    `scripts/scadenzario_iso.py`;
  - `iso/registro-nc.md`, `iso/elenco-documenti.md`, `iso/audit/`,
    `iso/riesami/`, `iso/modelli/`.

Non scrivere mai password o credenziali nei file. Annota solo dove sono salvate
(es. nella sezione **Password** della pagina **Modifica**).

## Fase 1: Scoperta silenziosa (prima di scrivere all'utente)

Esegui in silenzio:

1. **Mappa del contesto aziendale e Conoscenza viva:** parti dalla mappa del
   contesto ricevuta all'inizio della conversazione ed elenca/leggi le pagine
   già presenti nel Brain tramite `company_brain_knowledge` (via `tool_call`).
2. **Documenti nel Brain:** cerca tramite `company_documents_search` (via
   `tool_call`) certificati attivi, Manuale Qualità, politica integrata,
   procedure, istruzioni operative, registro NC/CAPA, rapporti di audit,
   Riesame della Direzione, tarature, DVR e formazione D.Lgs. 81/08.
3. **App collegate e stato locale:** controlla le app collegate tramite
   `manage_connections` (`status`: posta, SharePoint, OneDrive, Google Drive,
   Excel, Google Sheets, Google Calendar, SafetyCulture, MaintainX), ispeziona
   `iso/` e controlla le attività pianificate con `cronjob_manage`.

Ricava dinamicamente dai certificati e dai documenti reali quali norme
l'azienda possiede davvero (ISO, UNI, SOA, ESG/B Corp, certificazioni di
prodotto o di settore), numero certificato, ente certificatore, campo di
applicazione, sedi coperte, data scadenza ed eventuali rilievi aperti
dall'ultimo audit.

## Fase 2: Restituzione immediata (3-5 righe)

Apri la prima risposta sintetizzando in 3-5 righe concrete cosa hai già trovato:

- quali certificazioni e norme risultano effettivamente attive (con ente e
  scadenza se trovati);
- quali archivi documentali, app di ispezione/manutenzione o pagine di
  Conoscenza viva risultano già presenti;
- eventuali scadenze o rilievi di audit già visibili.

Non nominare mai strumenti interni o file di sistema. Usa sempre le parole di
Nadia (**Brain**, **Conoscenza viva**, **App**, **Azienda -> Brain ->
Aggiungi fonte**, **Modifica -> Password**, **Attività pianificate**, **Skill
aziendali**).

## Fase 3: Configurazione guidata solo per ciò che manca

Procedi **un passo alla volta**, massimo 3 domande brevi per turno:

1. **Fonti e app mancanti**:
   - se gli archivi del sistema di gestione stanno su un'app supportata non
     ancora collegata, proponi il collegamento diretto o dalla sezione **App**;
   - se Manuale, procedure, rapporti di taratura e attestati formazione sono su
     server o cartelle locali, spiega come aggiungerli in **Azienda -> Brain ->
     Aggiungi fonte** o accettali caricati in chat;
   - se serve l'accesso al portale dell'ente certificatore o di laboratori di
     taratura, chiedi di salvare le credenziali in **Modifica -> Password**
     (MAI in chat);
   - se l'azienda lavora solo con file locali ed email, procedi subito in
     modalità locale senza blocchi.
2. **Perimetro e calendario** (solo ciò che non risulta già nel Brain, max 3
   domande per turno):
   - quali certificazioni sono attive oggi e quali sono in progetto nei prossimi
     12 mesi?
   - data del prossimo audit interno e della prossima visita di sorveglianza o
     rinnovo con l'ente certificatore?
   - chi sono i referenti proprietari per Qualità, Sicurezza/RSPP,
     Manutenzione/Tarature e Risorse Umane (formazione)?
3. **Canale di consegna**:
   - chiedi su quale canale vuole ricevere gli avvisi periodici (canale Alveare,
     email, Telegram o WhatsApp).

## Fase 4: Salvataggio nel Brain, stato operativo e avvio

1. Salva perimetro certificazioni, ruoli e regole nel Brain tramite
   `company_brain_write` con `owner` esplicito e chiedi alla persona di
   confermare le bozze provvisorie (`company_brain_knowledge` `confirm` o nella
   Conoscenza viva del Brain). Salva eventuali convenzioni di codifica
   documentale o cartelle audit nelle **Skill aziendali** tramite
   `save_company_skill`.
2. Salva `iso/stato-avvio.md` (`stato: completo` o `stato: parziale` con i soli
   gap operativi/fonti, app collegate e canale scelto) e popola
   `iso/scadenzario.csv` con tutte le date rilevate.
3. Mostra le tre **Attività pianificate** (in pausa all'avvio):
   - *Non conformità e azioni correttive aperte* (lunedì 09:00);
   - *Scadenze certificati, tarature e verifiche (60 giorni)* (giorno 1 del mese
     alle 09:00, inclusa la revisione mensile dei miglioramenti osservati);
   - *Stato preparazione prossimo audit* (giovedì 09:00).
   Proponi quali attivare e configura il canale scelto.
4. Proponi il primo passo immediato: scansione completa dello scadenzario o
   verifica dei rilievi dell'ultimo audit.
