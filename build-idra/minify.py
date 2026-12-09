# -*- coding: utf-8 -*-
"""Minifica body.full.html -> body.html per il corpo pagina Shopify.
- toglie i commenti CSS
- comprime gli spazi attorno a { } : ; , >
- toglie l'indentazione del markup
Il contenuto testuale non viene mai toccato.
"""
import re, pathlib

SRC = pathlib.Path(__file__).with_name("body.full.html")
OUT = pathlib.Path(__file__).with_name("body.html")

raw = SRC.read_text(encoding="utf-8")

m = re.search(r"<style>\n(.*?)\n</style>", raw, re.S)
assert m, "blocco <style> non trovato"
css = m.group(1)

# 1. commenti CSS
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
# 2. spazi attorno ai separatori
css = re.sub(r"\s*([{};:,>])\s*", r"\1", css)
# 3. spazi residui (newline, indentazione) -> uno solo
css = re.sub(r"\s+", " ", css).strip()
# 4. punto e virgola prima della graffa di chiusura
css = css.replace(";}", "}")
# attenzione: il passo 2 mangia lo spazio nei selettori discendenti dopo ">"
# ma non dopo i due punti delle pseudo-classi: li ricontrolliamo
assert "@keyframes rcm-slide{" in css

head = raw[: m.start()]
tail = raw[m.end():]

# markup: via l'indentazione e le righe vuote
tail_lines = [ln.rstrip() for ln in tail.split("\n")]
tail = "\n".join(ln for ln in (l.lstrip() if l.startswith(" ") else l for l in tail_lines) if ln != "")

out = head + "<style>" + css + "\n</style>" + tail
OUT.write_text(out, encoding="utf-8")
print("body.html:", len(out.encode("utf-8")), "byte")
