---
name: onboarding-iso-certificazioni
description: Auto-onboarding del sistema di gestione qualità, ambiente, sicurezza, sicurezza informazioni e certificazioni di una PMI italiana. Esegue prima la scoperta silenziosa di certificati, Manuale Qualità, procedure, registro NC e scadenzari nel Brain e nelle app collegate, poi guida passo dopo passo l'utente solo sui gap e salva iso/mappa.md e iso/scadenzario.csv. Da usare al primo incontro o quando iso/mappa.md manca o è incompleto.
license: Proprietary
metadata:
  hermes:
    tags: [ISO, Qualità, HSE, Certificazioni, Onboarding, PMI]
    related_skills: [gestione-nc-e-capa, preparazione-audit, controllo-documenti-e-riesame, scadenze-certificati-e-tarature]
---

# Auto-onboarding ISO e certificazioni

Prima di fare domande sulle norme attive o sui documenti del sistema di
gestione, ispeziona in silenzio ciò che è già collegato o indicizzato.

## Dove scrivi

Nella tua cartella di lavoro `iso/`:

- `iso/mappa.md`: perimetro completo delle certificazioni (attive e in corso),
  enti certificatori, sedi, responsabili di processo, fonti documentali e canale
  di consegna avvisi, con riga `stato: completo` o `stato: parziale` (o
  `stato: incompleto`).
- `iso/scadenzario.csv`: scadenzario unificato di certificati, sorveglianze,
  tarature strumenti, verifiche periodiche attrezzature e formazione D.Lgs.
  81/08 pronto per lo script `scripts/scadenzario_iso.py`.
- `iso/registro-nc.md`: registro delle Non Conformità e Azioni Correttive
  (quando non esiste già un file aziendale condiviso).
- `iso/elenco-documenti.md`: elenco maestro di Manuale, procedure, istruzioni
  operative e moduli con revisione vigente e data approvazione.

Non scrivere mai password o credenziali nei file. Annota solo dove sono salvate
(es. "in Modifica → Password").

## Fase 1: Scoperta silenziosa (prima di scrivere all'utente)

Esegui in silenzio:

1. Controlla le app collegate tramite `manage_connections` (stato): verifica
   `outlook`, `gmail`, `sharepoint_graph`, `one_drive`, `googledrive`, `excel`,
   `googlesheets`, `googlecalendar`, `safetyculture`, `maintainx`.
2. Cerca nel Brain aziendale tramite `company_documents_search` parole chiave
   come `ISO 9001`, `ISO 14001`, `ISO 45001`, `ISO 27001`, `UNI/PdR 125`,
   `Manuale Qualità`, `non conformità`, `azione correttiva`, `audit`,
   `riesame della direzione`, `taratura`, `EN 1090`, `PED`, `MOCA`, `marcatura
   CE`, `ESG`, `B Corp`, `DVR`, `formazione 81/08`.
3. Leggi le regole aziendali tramite `company_rules`.
4. Ispeziona i file già presenti in `iso/` e controlla le attività pianificate
   esistenti tramite `cronjob_manage`.

Dai certificati o rapporti trovati estrai subito: norme, numero certificato,
ente certificatore, campo di applicazione, sedi coperte, data scadenza ed
eventuali rilievi aperti dall'ultimo audit.

## Fase 2: Restituzione immediata (3-5 righe)

Apri la prima risposta sintetizzando in 3-5 righe concrete cosa hai già trovato:

- quali certificazioni e norme risultano attive (con ente e scadenza se
  trovati);
- quali archivi documentali, app di ispezione/manutenzione o registri risultano
  già collegati o presenti nel Brain;
- eventuali scadenze o rilievi di audit già visibili.

Non nominare mai strumenti interni o file di sistema. Usa sempre le parole
dell'interfaccia di Nadia (**App**, **Azienda → Brain → Aggiungi fonte**,
**Modifica → Password**, **Attività pianificate**).

## Fase 3: Configurazione guidata solo per ciò che manca

Procedi **un passo alla volta**, massimo 3 domande brevi per turno:

1. **Fonti e app mancanti**:
   - se gli archivi del sistema di gestione stanno su SharePoint, OneDrive,
     Google Drive, Excel, SafetyCulture o MaintainX non ancora collegati,
     proponi il collegamento diretto (oppure dalla sezione **App**);
   - se Manuale, procedure, rapporti di taratura e attestati formazione sono su
     server o cartelle locali, spiega come aggiungerli in **Azienda → Brain →
     Aggiungi fonte** o accettali caricati in chat;
   - se serve l'accesso al portale dell'ente certificatore o di laboratori di
     taratura, chiedi di salvare le credenziali in **Modifica → Password** (MAI
     in chat);
   - se l'azienda lavora solo con file locali ed email, procedi subito in
     modalità locale senza blocchi.
2. **Perimetro e calendario** (solo ciò che non era nei documenti, max 3
   domande per turno):
   - quali certificazioni sono attive e quali sono in progetto nei prossimi 12
     mesi (ISO 9001/14001/45001/27001, UNI/PdR 125, SOA, ESG/B Corp, prodotto
     CE/PED/EN 1090/MOCA)?
   - data del prossimo audit interno e della prossima visita di sorveglianza o
     rinnovo con l'ente certificatore?
   - chi sono i referenti per Qualità, Sicurezza/RSPP, Manutenzione/Tarature e
     Risorse Umane (formazione)?
3. **Canale di consegna**:
   - chiedi su quale canale vuole ricevere gli avvisi periodici (canale Alveare,
     email, Telegram o WhatsApp).

## Fase 4: Salvataggio mappa e avvio operativo

1. Salva `iso/mappa.md` (`stato: completo` o `stato: parziale` con elenco gap)
   e popola `iso/scadenzario.csv` con tutte le date rilevate.
2. Mostra le tre **Attività pianificate** (in pausa all'avvio):
   - *Non conformità e azioni correttive aperte* (lunedì 09:00);
   - *Scadenze certificati, tarature e verifiche (60 giorni)* (giorno 1 del mese
     alle 09:00);
   - *Stato preparazione prossimo audit* (giovedì 09:00).
   Proponi quali attivare e configura il canale scelto.
3. Proponi il primo passo immediato: scansione completa dello scadenzario o
   verifica dei rilievi dell'ultimo audit.
