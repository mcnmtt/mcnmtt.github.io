# Mattia Maucioni — sito personale

Sito statico per **https://mcnmtt.github.io/**, ispirato al layout essenziale della [pagina di Alexander Fraser](https://alexfraser.github.io/).

## Modificare i contenuti

- `index.html`: presentazione, contatti, attività recenti e sezioni della homepage.
- `research.html`: pubblicazioni e interessi di ricerca.
- `projects.html`: progetti selezionati.
- `bio.html`: biografia.
- `cv.html`: curriculum in formato web.
- `style.css`: impaginazione, foto e adattamento agli schermi piccoli.
- `assets/Mattia_Maucioni.jpg`: foto originale fornita da Mattia.

Formazione, esperienze, contatti, premi, certificazioni e brevetto sono aggiornati in base al PDF del profilo LinkedIn fornito da Mattia il 5 dicembre 2026. Il titolo di studio è una laurea magistrale con 110/110 e lode e menzione speciale per la carriera. Pubblicazioni, competenze tecniche e progetti includono anche le informazioni del [profilo GitHub pubblico](https://github.com/mcnmtt) e dei suoi repository. La pagina mantiene la lingua inglese del riferimento.

Il PDF originale e le anteprime di verifica non sono inclusi nel sito pubblicato.

## Anteprima locale

Dalla cartella del progetto:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Aprire `http://127.0.0.1:8000`. Non servono dipendenze o compilazione.

## GitHub Pages

Il repository pubblico è `mcnmtt/mcnmtt.github.io`. GitHub Pages pubblica dalla radice del branch `main`; `.nojekyll` mantiene la pubblicazione statica. Per aggiornare il sito basta inviare le modifiche a `main`.
