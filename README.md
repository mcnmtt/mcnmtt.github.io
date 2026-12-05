# Mattia Maucioni — sito personale

Sito statico per **https://mcnmtt.github.io/**, ispirato al layout essenziale della [pagina di Alexander Fraser](https://alexfraser.github.io/).

## Modificare i contenuti

- `index.html`: presentazione, contatti e sezioni della homepage.
- `research.html`: pubblicazioni e interessi di ricerca.
- `cv.html`: curriculum in formato web.
- `style.css`: impaginazione, foto e adattamento agli schermi piccoli.
- `assets/Mattia_Maucioni.jpg`: foto originale fornita da Mattia.
- `materials/`: risorse scaricabili, suddivise in cartelle per corso o argomento.

## Aggiungere materiali da scaricare

1. Creare una cartella sotto `materials/` con il titolo del corso o dell'argomento e inserirvi i file da scaricare.
2. Fare commit e push sul branch `main`, oppure caricarli direttamente dal sito GitHub.
3. Attendere il completamento del workflow **Deploy website** nella scheda Actions.

La pagina **Materials** raccoglie tutte le risorse: ogni cartella non vuota diventa una sezione con il suo nome come titolo. All'interno compaiono i file con nome, formato, dimensione e link per il download. Sono supportati PPTX, PDF e altri formati. I file con numeri iniziali vengono ordinati in modo naturale: `01`, `02`, `10`. Le sottocartelle sono raggruppate sotto il corso principale; eventuali file nella radice di `materials/` compaiono nella sezione **General materials**. Non occorre aggiornare manualmente l'HTML quando si aggiunge, rinomina o rimuove una cartella o un file.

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
