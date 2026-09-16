# -*- coding: utf-8 -*-
"""Trasforma la landing artifact 'Skin Longevity in Action' in HTML per una pagina Shopify.
- isola tutto il CSS sotto #rcm-convention (CSS nesting)
- sostituisce gli asset relativi con gli URL CDN Shopify
- sostituisce il form (archivio Claude + formsubmit) con il form contatti nativo Shopify
"""
import re, sys, pathlib

SRC = "/root/.claude/projects/-home-user-Recharge-Me/bfd821f2-67b9-50fd-a5cd-87bdcef8daac/tool-results/artifact-eec00199-1789543720-048f.html"
OUT = "/home/user/Recharge_Me/build/convention-page-body.html"

CDN = "https://cdn.shopify.com/s/files/1/0903/3144/7673/files/"
ASSETS = {
    "boarding-pass.png":     CDN + "convention-boarding-pass.png?v=1789547435",
    "hotel.jpg":             CDN + "convention-hotel.jpg?v=1789547435",
    "nadia.jpg":             CDN + "convention-nadia.jpg?v=1789547434",
    "window.jpg":            CDN + "convention-window.jpg?v=1789547434",
    "video/monica.jpg":      CDN + "convention-poster-monica.jpg?v=1789547434",
    "video/francesca.jpg":   CDN + "convention-poster-francesca.jpg?v=1789547435",
    "video/daiana.jpg":      CDN + "convention-poster-daiana.jpg?v=1789547434",
    "video/monica.mp4":      CDN + "convention-monica.mp4?v=1789547436",
    "video/francesca.mp4":   CDN + "convention-francesca.mp4?v=1789547437",
    "video/daiana.mp4":      CDN + "convention-daiana.mp4?v=1789547437",
}

raw = pathlib.Path(SRC).read_text(encoding="utf-8")

# --- 1. isola il blocco CSS della landing (il secondo <style>, quello con la palette) ---
m = re.search(r'<style>\n(/\* Palette Recharge Me.*?)</style>', raw, re.S)
assert m, "blocco CSS della landing non trovato"
css = m.group(1)

# --- 2. isola il markup, da <header class="hero"> fino a </div> della barra sticky ---
start = raw.index('<header class="hero">')
end = raw.index('<script>\n(function(){')
html = raw[start:end]

# --- 3. il <script> finale va riscritto da zero (vedi sotto) ---

# ============ CSS: adattamenti per il nesting sotto #rcm-convention ============
# :root e body diventano '&' cioè #rcm-convention stesso
css = css.replace(':root{\n  color-scheme:light;', '&{\n  color-scheme:light;')
css = css.replace('body{\n  margin:0;background:var(--paper);color:var(--ink);', '&{\n  margin:0;background:var(--paper);color:var(--ink);')
css = css.replace('body{font-size:16px}', '&{font-size:16px}')
css = css.replace('body{padding-bottom:96px}', '&{padding-bottom:96px}')
assert '\nbody{' not in css and ':root{' not in css, "restano selettori body/:root non convertiti"

# ============ asset: percorsi relativi -> CDN Shopify ============
def swap(text):
    for rel, url in ASSETS.items():
        text = text.replace('"%s"' % rel, '"%s"' % url)
    return text
css  = swap(css)
html = swap(html)
for rel in ASSETS:
    assert '"%s"' % rel not in html and '"%s"' % rel not in css, "asset non sostituito: " + rel

# ============ form: da archivio Claude a form contatti nativo Shopify ============
form_old_start = html.index('    <form id="full">')
form_old_end   = html.index('</form>', form_old_start) + len('</form>')
form_new = '''    <form id="full" method="post" action="/pages/convention-skin-longevity#checkin" accept-charset="UTF-8">
      <input type="hidden" name="form_type" value="contact">
      <input type="hidden" name="utf8" value="✓">
      <div class="field">
        <label for="nome">Nome e cognome</label>
        <input id="nome" name="contact[name]" type="text" placeholder="Il tuo nome" required>
      </div>
      <div class="field">
        <label for="attivita">Nome attività</label>
        <input id="attivita" name="contact[Nome attività]" type="text" placeholder="Il tuo centro o istituto" required>
      </div>
      <div class="field">
        <label for="telefono">Telefono</label>
        <input id="telefono" name="contact[phone]" type="tel" placeholder="Per richiamarti" required>
      </div>
      <div class="field">
        <label for="email">Email</label>
        <input id="email" name="contact[email]" type="email" placeholder="Per la conferma" required>
      </div>
      <div class="field">
        <label for="persone">Numero di partecipanti</label>
        <select id="persone" name="contact[Numero di partecipanti]">
          <option value="1">1 persona</option>
          <option value="2">2 persone</option>
          <option value="3">3 persone</option>
          <option value="4">4 persone</option>
          <option value="5 o più">5 o più persone</option>
        </select>
      </div>
      <div class="field full">
        <label for="note">Intolleranze, allergie o note</label>
        <input id="note" name="contact[body]" type="text" placeholder="Se ce ne sono, scrivile qui">
      </div>
      <button class="btn" id="send" type="submit">Prenota il tuo posto</button>
      <p class="callback">Ti richiamiamo entro 24 ore per confermare posto e camera.</p>
    </form>'''
html = html[:form_old_start] + form_new + html[form_old_end:]

# ============ CSS aggiuntivo: breakout full-bleed + neutralizzazione del tema ============
shell_tpl = '''/* ── Landing Convention Recharge Me ──────────────────────────────
   Tutto il CSS vive sotto #rcm-convention: nessuna regola esce e
   nessuna regola del tema entra (un id batte qualsiasi classe). */

/* Il tema incapsula page.content in .container--md dentro .padding--section
   e stampa un <h1> col titolo pagina: qui li neutralizziamo, ma solo
   per il container che ospita questa landing. */
.rich-text:has(#rcm-convention){padding:0!important}
.padding--section:has(#rcm-convention){padding:0!important}
.container:has(#rcm-convention){max-width:100%!important;width:100%!important;padding:0!important;margin:0!important;gap:0!important}
.container:has(#rcm-convention) > h1.heading{display:none}
.rte:has(#rcm-convention){max-width:none!important;margin:0!important;padding:0!important}

#rcm-convention{
  /* occupa tutta la larghezza resa disponibile dalle regole qui sopra:
     niente 100vw, così non compare mai scroll orizzontale da scrollbar */
  box-sizing:border-box;width:100%;display:block;text-align:initial;
}
/* l'header del tema è sticky: gli anchor non devono finirci sotto */
#rcm-convention [id]{scroll-margin-top:96px}

#rcm-convention{
__CSS__

  /* reset difensivi contro gli stili .rte del tema */
  & ul,& ol{margin:0;padding:0;list-style:none}
  & details.terms ul{padding-left:20px;list-style:disc;margin:0}
  & video{display:block;max-width:100%}
  & button,& input,& select,& textarea{font-family:inherit;margin:0}
  & table{border:0}
}
'''
shell = shell_tpl.replace("__CSS__", "\n".join("  " + line if line.strip() else line for line in css.rstrip().split("\n")))

# ============ script: gestione ritorno da Shopify (?contact_posted=true) ============
script = '''<script>
(function(){
  var WA = '393516513743';
  var wa = document.getElementById('wa');
  if (wa) wa.href = 'https://wa.me/' + WA;

  // Shopify processa il form contatti e rimanda qui con ?contact_posted=true
  if (/[?&]contact_posted=true/.test(window.location.search)) {
    var form = document.getElementById('full');
    var thanks = document.getElementById('thanks');
    if (form) form.hidden = true;
    if (thanks) {
      thanks.hidden = false;
      thanks.scrollIntoView({behavior:'smooth', block:'center'});
    }
  }
})();
</script>'''

out = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
       '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
       '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300;0,400;0,600;1,300&display=swap">\n'
       '<style>\n' + shell + '</style>\n\n'
       '<div id="rcm-convention">\n' + html.rstrip() + '\n\n' + script + '\n</div>\n')

pathlib.Path(OUT).write_text(out, encoding="utf-8")
print("scritto:", OUT, len(out), "byte")
