# Mattia Maucioni — sito personale

Sito statico per **https://mcnmtt.github.io/**, ispirato al layout essenziale della [pagina di Alexander Fraser](https://alexfraser.github.io/).

## Modificare i contenuti

- `index.html`: presentazione, contatti e sezioni della homepage.
- `research.html`: pubblicazioni e interessi di ricerca.
- `cv.html`: curriculum in formato web.
- `style.css`: impaginazione, foto e adattamento agli schermi piccoli.
- `assets/Mattia_Maucioni.jpg`: foto originale fornita da Mattia.
- `materials/`: risorse scaricabili, organizzate in categorie e corsi.

## Aggiungere materiali da scaricare

1. Inserire i file nella cartella del corso sotto la categoria, ad esempio `materials/formazione-docenti/L8 - AI per Personalizzazione, Recupero e Potenziamento/`.
2. Fare commit e push sul branch `main`, oppure caricarli direttamente dal sito GitHub.
3. Attendere il completamento del workflow **Deploy website** nella scheda Actions.

Sotto **Materials** nella homepage compaiono i collegamenti alle categorie, per esempio **Formazione Docenti**. Ogni categoria apre una propria pagina con i corsi come sezioni e i rispettivi download. Per un nuovo corso basta aggiungere una cartella dentro la categoria; per una nuova categoria, per esempio **Lezioni Triennale**, creare `materials/lezioni-triennale/` con le cartelle dei corsi al suo interno. Il collegamento in homepage e la pagina della categoria vengono creati automaticamente alla pubblicazione.

La pagina generale `materials/` mantiene l'indice di tutte le categorie. Sono supportati PPTX, PDF e altri formati, con nome, formato, dimensione e link di download. I file con numeri iniziali vengono ordinati in modo naturale: `01`, `02`, `10`. Le categorie vuote non compaiono; eventuali file senza corso sono raccolti sotto **General materials** nella relativa pagina. Non occorre aggiornare manualmente l'HTML quando si aggiunge, rinomina o rimuove una categoria, un corso o un file. Vedere `materials/README.md` per la struttura delle cartelle.

Formazione, esperienze, contatti, premi, certificazioni e brevetto sono aggiornati in base al PDF del profilo LinkedIn fornito da Mattia il 5 dicembre 2026. Il titolo di studio è una laurea magistrale con 110/110 e lode e menzione speciale per la carriera. Pubblicazioni, competenze tecniche e progetti includono anche le informazioni del [profilo GitHub pubblico](https://github.com/mcnmtt) e dei suoi repository. La pagina mantiene la lingua inglese del riferimento.

Il PDF originale e le anteprime di verifica non sono inclusi nel sito pubblicato.

## Anteprima locale

Dalla cartella del progetto:

```powershell
python scripts/build_site.py
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Aprire `http://127.0.0.1:8000`. Basta Python 3, senza pacchetti aggiuntivi. Dopo aver modificato i materiali, rieseguire lo script di build.

## GitHub Pages

Il repository pubblico è `mcnmtt/mcnmtt.github.io`. GitHub Pages usa il workflow `.github/workflows/pages.yml`: a ogni push su `main`, verifica la generazione dei materiali, prepara il sito statico in `_site/` e lo pubblica. Il generatore copia soltanto le pagine, i fogli di stile e gli asset pubblici, escludendo sorgenti, test e documentazione.

Per verificare il generatore in locale:

```powershell
python -m unittest discover -s tests
```

Se dopo un push il browser mostra la versione precedente, controllare che **Deploy website** sia terminato con successo e ricaricare con `Ctrl+F5`. GitHub Pages può mantenere una copia in cache per alcuni minuti.
