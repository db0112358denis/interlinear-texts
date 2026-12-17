import json, html, re
D = json.load(open('/home/claude/jaap/data.json'))
esc = lambda s: html.escape(str(s), quote=True)

def wspan(w, stop=False):
    r = w[2]
    if stop and not re.search(r'[.!?]$', r):
        r += '.'
    return f'<span class="w"><span class="g">{esc(w[3])}</span><span class="r">{esc(r)}</span></span>'

def group(ls):
    """Same pairing rule as the web page: in 4+ line stanzas, short half-lines go two per row."""
    out, run, np = [], [], 0
    def flush():
        nonlocal run
        if run:
            out.append('<div class="line">' + ''.join(run) + '</div>')
            run = []
    for l in ls:
        short = len(ls) >= 4 and len(l) <= 4 and len(' '.join(w[0] for w in l)) <= 25
        if short:
            for i, w in enumerate(l):
                run.append(wspan(w, stop=(i == len(l) - 1)).replace('class="w"', 'class="w pe"' if i == len(l) - 1 else 'class="w"', 1))
            np += 1
            if np == 2:
                flush(); np = 0
        else:
            flush(); np = 0
            out.append('<div class="line">' + ''.join(wspan(w, stop=(i == len(l) - 1)) for i, w in enumerate(l)) + '</div>')
    flush()
    return ''.join(out)

head = ''.join('<div class="line">' + ''.join(wspan(w) for w in l) + '</div>' for l in D['head'])

body = []
for s in D['sections']:
    sub = s.get('subRu') or ''
    h=(f'<h2 class="sec"><span class="t">{esc(s["titleRu"])}</span>'
       f'<span class="m">{esc(s["glossRu"])}{" · " + esc(sub) if sub else ""}</span></h2>')
    for k,x in enumerate(s['stanzas']):
        st=(f'<div class="st"><div class="n">{x["n"]}</div><div class="b">{group(x["l"])}'
            f'<p class="tr">{esc(x["tr"])}</p></div></div>')
        body.append(f'<div class="keep">{h}{st}</div>' if k==0 else st)

notes = [
    'Исходный текст — гурмукхи из базы данных Shabad OS (Шри Дасам Грантх, Джаап Сахиб). Язык — брадж-бхаша с санскритской, персидской и арабской лексикой.',
    'Кириллица передаёт текст так, как он звучит при пении: долгота гласных и ретрофлексные согласные не обозначаются, носовой призвук передан буквой «н».',
    'Над каждым словом — пословный перевод. Он точно следует порядку слов оригинала и служит ключом к тексту, а не связной фразой. Смысл строфы передан в переводе после неё.',
    '<b>Намастан / Намастван / Намо</b> переводятся как «поклон (Тебе)». В строфах чачри <b>хэ</b> — «(Ты) есть»; в строфах бхагвати <b>ке</b> — «что».',
    'Там, где толкователи расходятся, выбрано одно распространённое толкование.',
]

KHANDA = open('/home/claude/jaap/print/khanda.svg').read()

doc = f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Джаап Сахиб</title>
<style>
@page {{ size: 148mm 210mm; margin: 13mm 12mm 15mm 12mm;
  @bottom-center {{ content: counter(page); font: 8pt "Lora"; color: #000; }} }}
@page cover {{ margin: 0; @bottom-center {{ content: none; }} }}
@page plain {{ @bottom-center {{ content: none; }} }}
* {{ box-sizing: border-box; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ margin: 0; color: #000; font: 10pt/1.35 "Lora", serif; }}
.cover {{ page: cover; width: 148mm; height: 210mm; position: relative; break-after: page; }}
.frame {{ position: absolute; inset: 9mm; border: 1.6pt solid #000; }}
.frame::after {{ content: ""; position: absolute; inset: 1.6mm; border: 0.5pt solid #000; }}
.cv {{ position: absolute; inset: 9mm; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 15mm 10mm 12mm; }}
.ik {{ font: 46pt/1 "FreeSerif"; margin-bottom: 7mm; }}
.khanda {{ width: 50mm; height: auto; margin: 2mm 0 9mm; }}
.cv h1 {{ font: 600 29pt/1.05 "Lora"; margin: 0 0 3mm; letter-spacing: .02em; }}
.cv .by {{ font: italic 12pt/1.3 "Lora"; margin: 0 0 9mm; }}
.rule {{ width: 22mm; border-top: 0.8pt solid #000; margin: 0 auto 7mm; }}
.cv .desc {{ font: 9.5pt/1.45 "Lora"; max-width: 88mm; margin: 0; }}
.cv .foot {{ margin-top: auto; font: 8.5pt/1.4 "Fira Sans"; letter-spacing: .04em; }}
.intro {{ page: plain; break-after: page; padding-top: 4mm; }}
.intro h2 {{ font: 600 13pt "Lora"; margin: 0 0 4mm; text-align: center; }}
.intro p {{ margin: 0 0 2.6mm; font-size: 9.2pt; line-height: 1.45; text-align: justify; hyphens: auto; }}
.intro .howto {{ margin: 6mm auto 0; display: flex; justify-content: center; }}
.intro .howto .w .g {{ font-size: 7.5pt; }}
.head {{ text-align: center; margin: 2mm 0 6mm; }}
.head .line {{ justify-content: center; }}
.head .tr {{ text-align: center; border: 0; padding: 0; }}
.keep {{ break-inside: avoid; }}
.sec {{ break-after: avoid; margin: 7mm 0 3mm; text-align: center; }}
.sec .t {{ display: block; font: 600 12pt/1.2 "Lora"; }}
.sec .m {{ display: block; font: italic 8.5pt/1.3 "Lora"; margin-top: 1mm; }}
.sec::after {{ content: ""; display: block; width: 18mm; margin: 2.2mm auto 0; border-top: 0.6pt solid #000; }}
.st {{ display: grid; grid-template-columns: 7mm 1fr; column-gap: 1.5mm; break-inside: avoid; padding: 1.6mm 0 1.4mm; border-bottom: 0.4pt solid #999; }}

.n {{ font: 600 8.5pt/1 "Lora"; padding-top: 3.2mm; text-align: right; }}
.line {{ display: flex; flex-wrap: wrap; align-items: flex-end; gap: 0.6mm 2.2mm; margin: 0 0 0.6mm; }}
.w {{ display: inline-flex; flex-direction: column; align-items: center; text-align: center; flex: none; }}
.w.pe {{ margin-right: 2.2mm; }}
.g {{ font: 7pt/1.15 "Fira Sans", sans-serif; max-width: 30mm; min-width: min-content; margin-bottom: 0.4mm; color: #000; }}
.r {{ font: 600 10.6pt/1.2 "Lora", serif; white-space: nowrap; }}
.tr {{ font: italic 8.6pt/1.38 "Lora"; margin: 1.2mm 0 0.4mm; padding-left: 2.2mm; border-left: 0.6pt solid #000; }}
.end {{ text-align: center; margin-top: 8mm; font: 14pt "FreeSerif"; }}
.back {{ page: cover; break-before: page; width: 148mm; height: 210mm; position: relative; }}
.back .cv {{ justify-content: center; }}
.back .ik {{ font-size: 30pt; margin: 0; }}
.blank {{ page: plain; break-before: page; height: 1px; }}
</style></head><body>
<section class="cover"><div class="frame"></div><div class="cv">
  <div class="ik">ੴ</div>
  <h1>Джаап Сахиб</h1>
  <p class="by">Гуру Гобинд Сингх</p>
  {KHANDA}
  <div class="rule"></div>
  <p class="desc">Текст в кириллической транслитерации<br>с пословным переводом над каждым словом<br>и связным переводом каждой строфы</p>
  <div class="foot">ШРИ ДАСАМ ГРАНТХ</div>
</div></section>
<section class="intro">
  <h2>О тексте</h2>
  <p>Джаап Сахиб — первая бани Шри Дасам Грантха, сочинение Гуру Гобинд Сингха. Её 199 строф читают каждое утро как часть нитнема; она входит в пять бани, читаемых при Амрит Санчар.</p>
  {''.join(f'<p>{n}</p>' for n in notes)}
  <div class="howto"><span class="w"><span class="g">пословный перевод</span><span class="r">текст</span></span></div>
</section>
<main>
<div class="head">{head}<p class="tr">{esc(D["headTr"]["ru"])}</p></div>
{''.join(body)}
<div class="end">ੴ</div>
</main>
<!--PAD-->
<section class="back"><div class="cv"><div class="ik">ੴ</div></div></section>
</body></html>'''
import sys
pad=int(sys.argv[1]) if len(sys.argv)>1 else 0
doc=doc.replace('<!--PAD-->','<section class="blank"></section>'*pad)
open('/home/claude/jaap/print/book.html', 'w').write(doc)
print('ok', len(doc))
