# Materiali scaricabili

Le risorse sono organizzate su due livelli: **categoria → corso → file**.

La struttura attuale è:

```text
materials/
  formazione-docenti/
    L8 - AI per Personalizzazione, Recupero e Potenziamento/
      Incontro1.pdf
```

Nella homepage compare **Formazione Docenti**, che apre la pagina della categoria. Qui ogni cartella di corso diventa una sezione con i suoi download. I nomi delle cartelle dei corsi vengono mostrati come titoli.

Per un altro corso, crea una cartella dentro `formazione-docenti/` e inserisci i file. Per una nuova categoria, ad esempio **Lezioni Triennale**, crea `lezioni-triennale/` sotto `materials/` e poi le cartelle dei corsi al suo interno.

Fai commit e push sul branch `main`: pagine, collegamenti in homepage e download si aggiornano automaticamente. I trattini e gli underscore nei nomi delle categorie diventano spazi nei titoli. Le categorie vuote non vengono mostrate. Le pagine delle categorie sono generate in `_site/`; non occorre creare o modificare manualmente i loro `index.html`.

Sono supportati PPTX, PDF e altri formati di risorse. I file sono ordinati in modo naturale: `01`, `02`, `10`. Spazi e accenti sono ammessi nei nomi delle cartelle e dei file.

Ogni voce mostra nome, formato e dimensione, con un link per il download. `index.html`, `README.md` e i file nascosti non vengono elencati.
