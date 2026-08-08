# Archivio — contro il nozionismo

> Solo chi viene a conoscenza di qualcosa può contestualizzare l'informazione generica X.
> Le informazioni hanno un valore *funzionale*, relativo a dove vengono usate.

Questo vault non è una raccolta di appunti: è un **archivio alfanumerico** costruito col metodo Zettelkasten (letteralmente "scatola di schede"), pensato per un obiettivo preciso — trasformare nozioni isolate in conoscenza collegata e utilizzabile.

## Il problema che risolve

Una nozione presa da sola (una data, una definizione, un fatto) non vale niente: è intercambiabile, dimenticabile, morta. Diventa conoscenza solo quando:
1. la **riformuli con parole tue** (se non riesci, non l'hai capita — l'hai solo copiata),
2. la **colleghi** ad altro che già sai,
3. sai dire **dove/quando ti serve** (il suo valore funzionale, il contesto d'uso).

Ogni nota permanente in questo archivio è costretta a fare tutte e tre le cose. Non esistono note "sospese" senza collegamenti: se una nota non si collega a nulla, non è ancora conoscenza — è ancora una nozione grezza, e va lasciata nell'Inbox finché non matura.

## Struttura

| Cartella | Cosa contiene | Ruolo |
|---|---|---|
| `Inbox/` | Appunti grezzi, catturati al volo | Materiale non ancora processato — di passaggio |
| `Fonti/` | Una nota per ogni fonte (libro, articolo, corso...) | Ancora la conoscenza a *dove* viene da |
| `Archivio/` | Le note permanenti, con ID alfanumerico | Il vero archivio: atomico, collegato, ricercabile |
| `Templates/` | Modelli per i tre tipi di nota | Attrezzi per non deviare dal metodo |

`Indice.md` (nella radice) è il punto di ingresso: la mappa dei rami principali dell'archivio.

## Il sistema di ID alfanumerico

Ogni nota permanente in `Archivio/` ha un ID che ne fissa la posizione concettuale, **non** la sua posizione in una cartella. Le cartelle tematiche non esistono apposta: la struttura vive nei link, non nel filesystem.

Regola di costruzione dell'ID:
- Un ramo principale nuovo → numero progressivo: `1`, `2`, `3`...
- Una nota che approfondisce/deriva direttamente da un'altra → aggiungi una lettera: `1a`, `1b`, `1c`...
- Un ulteriore livello di approfondimento → aggiungi un numero: `1a1`, `1a2`...
- E così via, alternando lettera/numero: `1a1a`, `1a1b`...

```
1        - Conoscenza e nozionismo
  1a     - Valore funzionale dell'informazione
  1b     - Contestualizzazione vs nozione isolata
    1b1  - ...
2        - (prossimo ramo principale)
```

**Regola fondamentale: un ID, una volta assegnato, non si rinumera mai.** Se in futuro vuoi inserire una nota concettualmente "tra" due che esistono già, non rinumeri tutto: le assegni comunque un ID figlio (es. tra `1` e `2` nasce `1z` o un figlio di uno dei due), perché in un archivio che cresce nel tempo la stabilità dei riferimenti conta più dell'ordine perfetto.

### Sezioni come blocchi di ID riservati

Niente sottocartelle per ambito (scientifico, tecnico-scientifico, ecc.): appesantirebbero il filesystem e renderebbero ambigua una nota che appartiene a più ambiti. Al posto delle cartelle, ogni macro-ambito riceve un **blocco di numeri di primo livello riservato**, così l'ID stesso dice subito a che sezione appartiene una nota, restando comunque un archivio unico e liberamente collegabile.

| Blocco | Sezione |
|---|---|
| 1–9 | Meta / Metodo (riflessioni sul sistema stesso) |
| 10–19 | Scientifico |
| 20–29 | Tecnico-scientifico |
| 30–39 | *(libero per la prossima sezione)* |

I figli di una nota (`12a`, `12a1`...) restano sempre dentro il blocco del genitore, indipendentemente da quanto si approfondisca. Se un blocco si riempie (più di 9 rami di primo livello), si apre semplicemente la prossima decina libera e si aggiorna la legenda qui e in `Indice.md` — non si spostano mai gli ID già assegnati.

Una nota tecnica può linkare liberamente una nota scientifica o una nota meta: il blocco indica solo la provenienza concettuale primaria, non un confine rigido.

## Flusso di lavoro

1. **Cattura** — un'idea, una lettura, un dubbio finiscono subito in `Inbox/` con `Template - Appunto veloce`. Zero filtro, zero struttura: l'importante è non perderla.
2. **Ancora alla fonte** — se l'idea viene da un libro/articolo/corso, crea (o aggiorna) una nota in `Fonti/` con `Template - Fonte`. Qui riassumi *con parole tue*, mai copia-incolla.
3. **Processa** — entro pochi giorni, ogni appunto in Inbox va trasformato in una o più note permanenti in `Archivio/` (`Template - Nota permanente`), oppure scartato se non regge. Una nota grezza che resta in Inbox per settimane è nozionismo non ancora smaltito.
4. **Collega** — ogni nota permanente deve avere almeno: un genitore/contesto d'origine, e un collegamento non gerarchico ad almeno un'altra nota esistente. Se non trovi nessun collegamento sensato, probabilmente la nota è ancora troppo grezza o troppo generica.
5. **Rivedi** — ogni tanto apri `Indice.md` e il Graph View di Obsidian: i "buchi" (note isolate, rami senza figli da mesi) sono il segnale di dove il nozionismo si è insinuato.

## Regole anti-nozionismo (da rispettare in ogni nota permanente)

- **Mai copiare la fonte parola per parola.** Se non sai riformularlo, non lo sai ancora.
- **Ogni nota risponde anche a "dove mi serve?"**, non solo a "cos'è?". Una nozione senza contesto d'uso è morta.
- **Una nota, un'idea sola.** Se una nota parla di due concetti, dividila: l'atomicità è ciò che rende i collegamenti precisi invece che vaghi.
- **Niente nota senza almeno un collegamento.** Le note isolate vanno o collegate o rimandate all'Inbox.
