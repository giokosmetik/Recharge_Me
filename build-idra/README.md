# Landing Idratazione Profonda

Landing sull'idratazione profonda per `rechargemesystem.it`, costruita dal
rituale n. 4 del *Rituale Quotidiano di Longevità · Viso* (pag. 8) e dalla
*Guida Inverno · Rughe o pelle disidratata* della Dott.ssa Serena Missori.

- Pagina: `/pages/idratazione-profonda` — `gid://shopify/Page/722707874169` — **online**
- Bundle (attivi, pubblicati su Online Store, con foto e metafield):
  - Essential — `idratazione-profonda-essential` — €255
  - Intensive — `idratazione-profonda-intensive` — €329
  - Completa — `idratazione-profonda-completa` — €395

## Le tre routine

| Fase | Essential | Intensive | Completa |
|---|---|---|---|
| Detersione | Affinity **in regalo** | • | • |
| Siero spray | Hydra €57 | • | • |
| Siero cosmeceutico | GABA+ €107 | • | • |
| Crema | Regen-Age €94 | • | • |
| Maschera 2×/sett. | — | Skin Balance €78 | • |
| Integratore | — | — | Vital NAD+ €67 |
| Somma a pagamento | €258 | €336 | €403 |
| Prezzo bundle | €255 | €329 | €395 |

Eye Lift è fuori dai rituali: è contorno occhi, un'altra esigenza. Affinity è in
regalo con ogni livello e apre sempre liste e foto, perché è il primo step del
rituale viso.

## Design

Impianto tipografico della landing Pro Lift: Cormorant Garamond per i titoli,
Open Sans per il testo, titoli fino a 72px, sezioni a tutta pagina.

Palette: blu invernale (#1E2D3A, #35657F, #EAF2F7) con **#E3F0E3** come secondo
colore, che richiama la linea SkinRegen — GABA+, Regen-Age, Skin Balance. Niente
rosa. Il beige #EFEAE3 marca la colonna "ruga" nel confronto, per non usare il
verde su ciò che non è prodotto.

Sezioni: hero · ticker scorrevole · cosa succede alla pelle · linea vs ruga ·
4 errori · il rituale · focus BioSuRice · le tre routine · fuori e dentro ·
test di efficacia · FAQ accordion · CTA finale · barra rassicurazioni.

Nelle card il prodotto in regalo chiude la lista, dopo quelli a pagamento;
nel rituale e nei metafield `modo_d_uso` Affinity resta il primo step.

`@keyframes` sta a livello globale, fuori dal blocco `#rcm-idra`: dentro una
regola annidata è invalido e il browser lo scarta, quindi il ticker non scorreva.

La colonna "ruga" usa un neutro freddo (#E4E9ED) della stessa famiglia del fondo:
il beige stonava, e il verde è riservato ai prodotti.

## Scelte tecniche

CSS annidato sotto `#rcm-idra`, container del tema neutralizzato via `:has()`,
HTML nel body della pagina: le scritture sul tema pubblicato restano bloccate,
quindi il template dedicato alla Pro Lift non è replicabile da qui.

Le card delle routine usano le foto bundle, ritagliate in quadrato con
`object-position:center 76%` perché i prodotti stanno nella metà bassa
dell'inquadratura originale.

Niente prezzi barrati: su prodotti nuovi senza storico ricadrebbero nella
direttiva Omnibus, che impone di riferirsi al prezzo più basso dei 30 giorni
precedenti.

## Metafield dei bundle

19 metafield `custom` per prodotto, sul modello delle schede SkinRegen:
`tipo_di_prodotto` (Trattamento viso completo), `breve_descrizione`,
`modo_d_uso`, `consigli_dermocosmetici`, `ingredienti`, `faq`, `inci`,
`titolo_scopri_risultati`, `frase_risultati_immediati_`, i tre blocchi
`titolo_test_*`/`testo_test_*`, lo spot ingrediente BioSuRice con immagine, e
`immagine_test`.

**Non compilati:** `review_1..4`. Sono testimonianze clienti: copiarle da GABA+
o Regen-Age significherebbe attribuire a questi bundle recensioni scritte per
altri prodotti. Vanno scritte o raccolte per questi rituali.

## Rimosso su richiesta

Il disclaimer "Quando rivolgersi al medico", che veniva dalla guida Missori.
Resta valido come nota su schede prodotto o materiali informativi.

## Da valutare

- Sovrapposizione con Beauty Box Hydra (€138): stesso nome, due prodotti su tre
  in comune con Essential
