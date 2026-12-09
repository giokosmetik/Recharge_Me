# Landing Idratazione Profonda

Landing sull'idratazione profonda per `rechargemesystem.it`, costruita dal
rituale n. 4 del *Rituale Quotidiano di Longevità · Viso* (pag. 8) e dalla
*Guida Inverno · Rughe o pelle disidratata* della Dott.ssa Serena Missori.

- Pagina: `/pages/idratazione-profonda` — `gid://shopify/Page/722707874169` — **in bozza**
- Bundle (tutti **in bozza**):
  - Essential — `idratazione-profonda-essential` — €369
  - Intensive — `idratazione-profonda-intensive` — €445
  - Completa — `idratazione-profonda-completa` — €509

## Le tre routine

| Fase | Essential | Intensive | Completa |
|---|---|---|---|
| Detersione | Affinity €37 | • | • |
| Siero spray | Hydra €57 | • | • |
| Siero occhi | Eye Lift €78 | • | • |
| Siero cosmeceutico | GABA+ €107 | • | • |
| Crema | Regen-Age €94 | • | • |
| Maschera 2×/sett. | — | Skin Balance €78 | • |
| Integratore | — | — | Vital NAD+ €67 |
| Somma singoli | €373 | €451 | €518 |
| Prezzo bundle | €369 | €445 | €509 |

Prezzi tarati sulla convenzione dello store: i kit non scontano, arrotondano
(Beauty Box Hydra: somma €139 → €138). La leva è l'omaggio, come su Pro Lift.

## Scelte tecniche

Stessa impalcatura della landing Convention: tutto il CSS annidato sotto
`#rcm-idra`, container del tema neutralizzato via `:has()`, HTML nel body della
pagina perché le scritture sul tema pubblicato restano bloccate.

Le card delle routine non usano un'immagine bundle — che non esiste — ma una
fila delle foto prodotto reali già sul CDN. Nessun asset nuovo da produrre.

Niente prezzi barrati: su prodotti nuovi senza storico un "da €373 a €369"
ricade nella direttiva Omnibus, che impone di riferirsi al prezzo più basso
praticato nei 30 giorni precedenti.

## Da completare

- Immagine di copertina per i tre bundle (ora nessuna)
- Decidere l'omaggio, se si vuole replicare la leva di Pro Lift
- Valutare la sovrapposizione con Beauty Box Hydra (€138)
- Il potenziamento Vit E del PDF non è in pagina: aggiunto solo se serve
