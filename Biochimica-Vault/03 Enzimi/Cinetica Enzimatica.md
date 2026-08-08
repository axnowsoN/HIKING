---
tags: [biochimica/enzimi]
---

# Cinetica Enzimatica

La cinetica enzimatica studia **quanto velocemente** un enzima catalizza una reazione, e come questa velocità dipende da fattori come la concentrazione di substrato.

## Relazione tra velocità e concentrazione di substrato

Se si aumenta gradualmente la concentrazione di substrato [S] mantenendo costante la quantità di enzima, la velocità iniziale della reazione (V₀):
1. Aumenta rapidamente a basse [S]
2. Rallenta la sua crescita
3. Raggiunge un **plateau**: la velocità massima (**Vmax**), quando tutti i siti attivi disponibili sono saturi di substrato

Questo andamento produce una curva a forma di iperbole, descritta dal modello di **Michaelis-Menten**.

## Equazione di Michaelis-Menten

```
V0 = (Vmax * [S]) / (Km + [S])
```

Due parametri chiave:

- **Vmax**: velocità massima raggiungibile dalla reazione, quando l'enzima è completamente saturo di substrato
- **Km (costante di Michaelis)**: concentrazione di substrato alla quale la velocità è pari a metà di Vmax. È una misura inversa dell'**affinità** dell'enzima per il substrato:
  - **Km basso** → alta affinità (l'enzima raggiunge metà della velocità massima già a basse [S])
  - **Km alto** → bassa affinità

## Inibizione enzimatica

Molte molecole possono ridurre l'attività di un enzima:

### Inibizione competitiva
Una molecola simile al substrato compete per lo stesso sito attivo. Effetto: **aumenta il Km apparente** (serve più substrato per raggiungere metà Vmax), ma **Vmax resta invariata** (a concentrazioni di substrato sufficientemente alte, il substrato "vince" sull'inibitore).

### Inibizione non competitiva
L'inibitore si lega a un sito diverso dal sito attivo (spesso alterando la forma dell'enzima), riducendo l'efficienza catalitica indipendentemente dalla concentrazione di substrato. Effetto: **riduce la Vmax**, il **Km resta invariato**.

## Rilevanza biologica e farmacologica

- Molti farmaci agiscono come **inibitori enzimatici** (es. molti antibiotici e antivirali)
- La **regolazione enzimatica** (attivazione/inibizione controllata) è il meccanismo con cui le cellule regolano le vie metaboliche in tempo reale — un tema centrale nelle note sul [[Bioenergetica e ATP|metabolismo]]

## Da approfondire
- [[Bioenergetica e ATP]]
- [[Glicolisi]]

#biochimica/enzimi
