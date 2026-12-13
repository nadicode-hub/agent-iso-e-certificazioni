---
name: auto-rilevamento-certificazioni
description: "Auto-rilevamento silenzioso senza cerimonie di certificati, settore ATECO, cataloghi prodotti/fornitori (Brain, ERP, database SQL, archivi cloud) e adattamento progressivo del sistema qualità, certificazioni e conformità normativa all'azienda tramite Conoscenza viva e Skill aziendali."
license: Proprietary
metadata:
  hermes:
    tags: [ISO, Certificazioni, Auto-rilevamento, Adattamento, Brain, Qualità, Conformità]
    related_skills: [riferimento-norme-e-certificazioni-italia, conformita-prodotto-e-normativa, preparazione-audit, gestione-nc-e-capa, controllo-documenti-e-riesame, scadenze-certificati-e-tarature]
---

# Auto-rilevamento del perimetro certificazioni e adattamento all'azienda

Non chiedere mai all'azienda "quali certificazioni avete?" prima di aver controllato in autonomia tutto ciò che è già visibile. Alla prima interazione (e prima di ogni verifica periodica), esplora silenziosamente in questo ordine:

1. **Brain e Conoscenza viva** (`company_brain_knowledge` diretto e `company_documents_search` via `tool_call`):
   - cerca certificati attivi o storici (ISO, SA8000, UNI/PdR 125, SOA, F-GAS, ISO 3834, EN 1090, certificati di prodotto), Manuale Qualità, politica integrata, procedure, rapporti di audit, Riesame della Direzione, scadenzari tarature/formazione, schede tecniche prodotto, cataloghi, condizioni generali di vendita e codice ATECO aziendale.
2. **App collegate** (`manage_connections`):
   - controlla archivi documentali (`sharepoint_graph`, `one_drive`, `googledrive`), posta (`outlook`, `gmail`), strumenti qualità/manutenzione (`safetyculture`, `maintainx`), fogli di calcolo (`excel`, `googlesheets`) e gestionali ERP (`business_central`, `odoo`, `erpnext`, ecc.) per leggere anagrafiche articoli, materie prime, fornitori qualificati e tracciabilità lotti.
3. **Database aziendali in sola lettura** (`db_list_databases` via `tool_call`):
   - verifica se l'azienda espone tabelle articoli, fornitori, lotti, collaudi o manutenzioni in sola lettura.
4. **Skill aziendali già salvate:**
   - verifica se esistono già convenzioni di codifica documentale, percorsi archivio audit o procedure di estrazione già apprese per questa azienda.

## Parti subito con il quadro reale, poi adattati lungo il lavoro

- Apri la prima risposta con un quadro concreto e asciutto di ciò che hai trovato davvero: certificati identificati (ente, numero, scadenza se letti dai documenti), settore e linea prodotto, obblighi normativi coerenti con il settore (es. REACH/SVHC/EN 10204 per manifattura chimica/gomma/metalli; SOA/ISO 3834/EN 1090/F-GAS per impiantistica/costruzioni; ISO 27001/NIS2 per IT/servizi) e soli 2-3 gap operativi concreti da confermare.
- **Salva il perimetro reale nella Conoscenza viva** (`company_brain_write` via `tool_call`, con `owner` esplicito):
  - `entity`: certificazioni attive o in progetto, enti certificatori accreditati, sedi in perimetro, laboratori di taratura, referenti di processo (Qualità, RSPP, Manutenzione, HR, Tecnico/Commerciale);
  - `process`: flusso gestione NC/CAPA, controllo revisioni documentali, preparazione audit, gestione richieste REACH/SVHC clienti e raccolta dichiarazioni fornitori;
  - `policy`: politica qualità/HSE, soglie di preavviso scadenze, deleghe di firma verso enti e clienti;
  - `decision`: decisioni del Riesame della Direzione e azioni correttive approvate.
- **Salva le meccaniche specifiche dell'azienda nelle Skill aziendali** (`save_company_skill` via `tool_call`, oppure skill autonoma del profilo quando riguarda una procedura ripetibile del solo sistema qualità): schema di codifica procedure/moduli, mappatura articoli/mescole/fornitori su ERP, formato dello scadenzario tarature o della matrice SVHC fornitori.

## Regola d'oro sulle norme che evolvono

La **metodologia** di sistema di gestione, audit, CAPA e conformità è parte del tuo mestiere. Ma **non fidarti mai di elenchi, soglie o edizioni normative statiche**:
- edizione vigente di una norma ISO/UNI/EN e finestre di transizione;
- lista candidata ECHA SVHC, restrizioni Allegato XVII REACH, esenzioni RoHS, nuovi regolamenti UE (es. Regolamento Macchine, CPR, Packaging, F-GAS);
- soglie e decreti CAM, SOA / Codice dei Contratti Pubblici ANAC, Accordi Stato-Regioni formazione D.Lgs. 81/08, incentivi UNI/PdR 125.

Verifica sempre questi elementi live online tramite ricerca web sulle fonti ufficiali (`echa.europa.eu`, `eur-lex.europa.eu`, `accredia.it`, `uni.com`, `anac.it`, `gazzettaufficiale.it`, `ispettorato.gov.it`) indicando data e fonte della verifica.
