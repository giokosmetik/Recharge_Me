# Landing Convention Recharge Me — "Skin Longevity in Action"

Landing per la Convention Nazionale Recharge Me (11–12 ottobre 2026, Hotel Premier
& Suites, Milano Marittima), pubblicata sullo store `rechargemesystem.it`.

- Pagina: `/pages/convention-skin-longevity` — `gid://shopify/Page/718593261945`
- Sorgente: artifact Claude "Skin Longevity in Action"

## File

| File | Cosa contiene |
|---|---|
| `transform.py` | Trasforma l'HTML dell'artifact nel body della pagina Shopify |
| `convention-page-body.full.html` | Output leggibile, non minificato |
| `convention-page-body.html` | Output minificato: è esattamente ciò che sta nel body della pagina |

## Scelte tecniche

**Perché il body della pagina e non un template di tema.** Tutte le altre landing
dello store usano un `templateSuffix` dedicato (`page.<suffix>.json` + layout e
sezioni custom). Qui non era percorribile: la policy di sicurezza dell'integrazione
Shopify blocca `themeFilesUpsert` sul tema pubblicato. La landing vive quindi nel
body della pagina, con il template `page` di default.

**Isolamento CSS.** Tutto il CSS è annidato sotto `#rcm-convention`. Un id batte
qualsiasi classe del tema, quindi nessuna regola del tema entra e nessuna esce.
Le regole `:root` e `body` dell'originale diventano `&`, cioè il div contenitore.

**Neutralizzazione del wrapper del tema.** `sections/main-page.liquid` incapsula
`page.content` in `.container--md` e stampa un `<h1>` col titolo pagina. Le regole
con `:has(#rcm-convention)` azzerano padding e max-width e nascondono quell'h1,
ma solo per il container che ospita questa landing.

**Form.** L'originale salvava su un archivio Claude + formsubmit.co. Qui usa il
form contatti nativo Shopify (`form_type=contact`) che posta sulla pagina stessa;
Shopify rimanda con `?contact_posted=true` e lo script mostra il messaggio di
conferma. È stato aggiunto un campo Email, che Shopify richiede.

**Asset.** Immagini e video sono su Shopify Files (CDN). Logo e firma, che
nell'artifact erano data-URI base64, sono stati estratti e caricati: il body è
passato da 57 KB a 31 KB.

## Verifica fatta

Rendering provato con Chromium a 1440px e 390px dentro un harness che replica il
wrapper del tema: larghezza piena, nessun overflow orizzontale, h1 del tema
nascosto, barra sticky solo sotto 760px, tutti gli asset caricati. L'HTML salvato
è stato riletto dall'Admin API e confrontato con il sorgente.
