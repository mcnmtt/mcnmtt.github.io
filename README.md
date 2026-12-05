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

I contenuti iniziali sono ricavati dal [profilo GitHub pubblico](https://github.com/mcnmtt) e dai suoi repository. Titolo di studio e voto sono aggiornati su indicazione diretta di Mattia: laurea magistrale con 110/110 e lode e menzione speciale per la carriera. La pagina mantiene la lingua inglese del riferimento.

## Anteprima locale

Dalla cartella del progetto:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Aprire `http://127.0.0.1:8000`. Non servono dipendenze o compilazione.

## GitHub Pages

Il repository pubblico è `mcnmtt/mcnmtt.github.io`. GitHub Pages pubblica dalla radice del branch `main`; `.nojekyll` mantiene la pubblicazione statica. Per aggiornare il sito basta inviare le modifiche a `main`.
