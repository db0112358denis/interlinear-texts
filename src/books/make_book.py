import re
"""Build a print HTML for one brochure: python3 make_book.py <jaap|chalisa> <ru|en> <pad>"""
import json, html, re, sys
TEXT, LANG = sys.argv[1], sys.argv[2]
PAD = int(sys.argv[3]) if len(sys.argv) > 3 else 0
RU = LANG == 'ru'
SLUG = {'jaap': 'jaap-sahib', 'chalisa': 'hanuman-chalisa'}[TEXT]
D = json.load(open({'jaap': '/home/claude/jaap/data.json', 'chalisa': '/home/claude/chalisa/data.json'}[TEXT]))
esc = lambda s: html.escape(str(s), quote=True)
FULL = f'https://db0112358denis.github.io/interlinear-texts/{SLUG}/?lang={LANG}'
SHORT = f'tinyurl.com/{SLUG}-{LANG}'
QR = open(f'/home/claude/books/qr-{SLUG}-{LANG}.svg').read()
QR = re.sub(r'<\?xml[^>]*>', '', QR)
QR = re.sub(r'<!DOCTYPE[^>]*>', '', QR)
QR = re.sub(r'<svg ', '<svg class="qr" ', QR, count=1)

def R(w): return w[2] if RU else w[0]
def G(w): return w[3] if RU else w[1]

def wspan(w, stop=False, pe=False):
    r = R(w)
    if stop and not re.search(r'[.!?]$', r):
        r += '.'
    h = f'<span class="w{" pe" if pe else ""}"><span class="g">{esc(G(w))}</span><span class="r">{re.sub(r"⟨(.+?)⟩", r"<u>\1</u>", esc(r))}</span></span>'
    return f'<span class="wb">{h}<span class="r">{esc(w[4])}</span></span>' if len(w) > 4 else h

def group(ls):
    out, run, np = [], [], 0
    def flush():
        nonlocal run
        if run:
            out.append('<div class="line">' + ''.join(run) + '</div>'); run = []
    for l in ls:
        short = TEXT == 'jaap' and len(ls) >= 4 and len(l) <= 4 and len(' '.join(w[0] for w in l)) <= 25
        if short:
            for i, w in enumerate(l):
                last = i == len(l) - 1
                run.append(wspan(w, stop=last, pe=last))
            np += 1
            if np == 2: flush(); np = 0
        else:
            flush(); np = 0
            out.append('<div class="line">' + ''.join(wspan(w, stop=(i == len(l) - 1)) for i, w in enumerate(l)) + '</div>')
    flush()
    return ''.join(out)

head = ''.join('<div class="line">' + ''.join(wspan(w) for w in l) + '</div>' for l in D['head'])
body = []
for s in D['sections']:
    sub = (s.get('subRu') if RU else s.get('sub')) or ''
    gl = s['glossRu'] if RU else s['gloss']
    title = s['titleRu'] if RU else s['title']
    h = (f'<h2 class="sec"><span class="t">{esc(title)}</span>'
         f'<span class="m">{esc(gl)}{" · " + esc(sub) if sub else ""}</span></h2>')
    for k, x in enumerate(s['stanzas']):
        st = (f'<div class="st"><div class="n">{esc(x["n"])}</div><div class="b">{group(x["l"])}'
              f'<p class="tr">{esc(x["tr"] if RU else x["t"])}</p></div></div>')
        body.append(f'<div class="keep">{h}{st}</div>' if k == 0 else st)

# ---------- per-text, per-language wording ----------
C = {
 ('jaap','ru'): dict(title='Джаап Сахиб', by='Гуру Гобинд Сингх', sym='ੴ', foot='ШРИ ДАСАМ ГРАНТХ',
   desc='Текст в кириллической транслитерации<br>с пословным переводом над каждым словом<br>и связным переводом каждой строфы',
   aboutH='О тексте', notes=[
   'Джаап Сахиб — первая бани Шри Дасам Грантха, сочинение Гуру Гобинд Сингха. Её 199 строф читают каждое утро как часть нитнема; она входит в пять бани, читаемых при Амрит Санчар.',
   'Исходный текст — гурмукхи из базы данных Shabad OS (Шри Дасам Грантх, Джаап Сахиб). Язык — брадж-бхаша с санскритской, персидской и арабской лексикой.',
   'Кириллическая транслитерация — по изданию «Джап Сахиб» на сайте Гобинд Садан (gobindsadan-rus.org).','<b>Произношение.</b> <u>д</u> — альвеолярный звук д; <u>н</u> — носовой н; <u>р</u> — альвеолярный р; <u>т</u> — альвеолярный т; х — лёгкое придыхание.',
   'Над каждым словом — пословный перевод. Он точно следует порядку слов оригинала и служит ключом к тексту, а не связной фразой. Смысл строфы передан в переводе после неё.',
   '<b>Намастан / Намастван / Намо</b> переводятся как «поклон (Тебе)». В строфах чачри <b>хэ</b> — «(Ты) есть»; в строфах бхагавати <b>ки</b> — «что».'],
   howG='пословный перевод', howR='текст', online='Онлайн-версия', onlineSub='с переключением на английский язык'),
 ('jaap','en'): dict(title='Jaap Sahib', by='Guru Gobind Singh', sym='ੴ', foot='SRI DASAM GRANTH',
   desc='Transliterated text<br>with a word-for-word gloss above every word<br>and a translation of every stanza',
   aboutH='About this text', notes=[
   'Jaap Sahib is the opening composition of the Sri Dasam Granth, by Guru Gobind Singh. Its 199 stanzas are recited every morning as part of Nitnem, and it is one of the five banis read at Amrit Sanchar.',
   'The source is the Gurmukhi text of the Shabad OS Database (Sri Dasam Granth, Jaap Sahib). The language is Braj Bhasha with Sanskrit, Persian and Arabic vocabulary.',
   'The transliteration uses a simple phonetic spelling: long vowels are written double (<i>aa, ee, oo</i>), and <i>ñ</i> marks a nasal vowel, as in <i>haiñ</i>.',
   'Above every word is its word-for-word gloss. It follows the original word order and is a key to the text, not an English sentence. The sense of each stanza is given after it.',
   '<b>Namastang / Namastvang / Namo</b> are glossed “salutation (to You)”. In the Chaachree stanzas <b>haiñ</b> is “(You) are”; in the Bhagvati stanzas <b>Ke</b> is “that”.'],
   howG='word-for-word gloss', howR='text', online='Read online', onlineSub='with a switch to Russian'),
 ('chalisa','ru'): dict(title='Хануман Чалиса', by='Госвами Тульсидас', sym='ॐ', foot='АВАДХИ · XVI ВЕК',
   desc='Текст в кириллической транслитерации<br>с пословным переводом над каждым словом<br>и связным переводом каждого стиха',
   aboutH='О тексте', notes=[
   'Хануман Чалиса — «Сорок стихов во славу Ханумана», гимн Госвами Тульсидаса (XVI век) на языке авадхи: две вступительные дохи, сорок чаупаи и заключительная доха.',
   'Текст соответствует стандартному изданию Gita Press. Кириллица передаёт произношение упрощённо: долгота гласных и ретрофлексные согласные не обозначаются, носовой призвук в конце слова обычно не пишется.',
   'Над каждым словом — пословный перевод. Он точно следует порядку слов оригинала и служит ключом к тексту, а не связной фразой. Смысл стиха передан в переводе после него.',
   '<b>Буква «х» после согласной</b> читается мягко: это не отдельный звук, а лёгкий выдох вместе с согласной. Сочетания <i>кх, гх, чх, тх, дх, пх, бх</i> произносятся слитно, как один звук.',
   'У многих имён в тексте несколько форм: Рама — также Рагхубар, Рагхупати, Рагхубир и Шрипати; Лакшман — Лакхан; Хануман — Паванкумар, Паванасут и Баджаранги.',
   '«Четыре плода» в первой дохе — четыре цели жизни: дхарма, артха, кама и мокша.'],
   howG='пословный перевод', howR='текст', online='Онлайн-версия', onlineSub='с переключением на английский язык'),
 ('chalisa','en'): dict(title='Hanuman Chalisa', by='Goswami Tulsidas', sym='ॐ', foot='AWADHI · 16TH CENTURY',
   desc='Transliterated text<br>with a word-for-word gloss above every word<br>and a translation of every verse',
   aboutH='About this text', notes=[
   'The Hanuman Chalisa, “Forty Verses in praise of Hanuman”, is a hymn by Goswami Tulsidas (16th century) in Awadhi: two opening dohas, forty chaupais and a closing doha.',
   'The text follows the standard Gita Press reading. The transliteration uses a simple phonetic spelling: long vowels are written double (<i>aa, ee, oo</i>), and <i>ñ</i> marks a nasal vowel at the end of a word, as in <i>chaaroñ</i>.',
   'Above every word is its word-for-word gloss. It follows the original word order and is a key to the text, not an English sentence. The sense of each verse is given after it.',
   'Many names appear in several forms: Ram is also Raghubar, Raghupati, Raghubeer and Shreepati; Lakshman is Lakhan; Hanuman is Pavankumaar, Pavanasut and Bajarangee.',
   'The “four fruits” in the first doha are the four aims of life: dharma, artha, kama and moksha.'],
   howG='word-for-word gloss', howR='text', online='Read online', onlineSub='with a switch to Russian'),
}[(TEXT, LANG)]

EMBLEM = open('/home/claude/jaap/print/khanda.svg' if TEXT == 'jaap' else '/home/claude/books/gada.svg').read()
RFONT = '"Lora", serif' if RU else '"Bitter", "Lora", serif'
RWEIGHT = '600'

linkblock = f'''<div class="link"><div class="lh">{esc(C["online"])}</div>{QR}
<div class="short">{esc(SHORT)}</div><div class="full">{esc(FULL)}</div><div class="lsub">{esc(C["onlineSub"])}</div></div>'''

doc = f'''<!DOCTYPE html><html lang="{LANG}"><head><meta charset="utf-8"><title>{esc(C["title"])}</title>
<style>
@page {{ size: 148mm 210mm; margin: 13mm 12mm 15mm 12mm;
  @bottom-center {{ content: counter(page); font: 8pt "Lora"; color: #000; }} }}
@page cover {{ margin: 0; @bottom-center {{ content: none; }} }}
@page plain {{ @bottom-center {{ content: none; }} }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; color: #000; font: 10pt/1.35 "Lora", "Bitter", serif; }}
.bt {{ font-family: "Bitter", serif; }}
.cover {{ page: cover; width: 148mm; height: 210mm; position: relative; break-after: page; }}
.frame {{ position: absolute; inset: 9mm; border: 1.6pt solid #000; }}
.frame::after {{ content: ""; position: absolute; inset: 1.6mm; border: 0.5pt solid #000; }}
.cv {{ position: absolute; inset: 9mm; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 15mm 10mm 12mm; }}
.ik {{ font: 46pt/1 "FreeSerif"; margin-bottom: 7mm; }}
.khanda {{ width: 50mm; height: auto; margin: 2mm 0 9mm; }}
.cv h1 {{ font: 600 {'29' if len(C['title'])<14 else '26'}pt/1.05 "Lora", "Bitter"; margin: 0 0 3mm; letter-spacing: .02em; }}
.cv .by {{ font: italic 12pt/1.3 "Lora"; margin: 0 0 9mm; }}
.rule {{ width: 22mm; border-top: 0.8pt solid #000; margin: 0 auto 7mm; }}
.cv .desc {{ font: 9.5pt/1.45 "Lora"; max-width: 92mm; margin: 0; }}
.cv .foot {{ margin-top: auto; font: 8.5pt/1.4 "Fira Sans"; letter-spacing: .04em; }}
.intro {{ page: plain; break-after: page; padding-top: 4mm; }}
.intro h2 {{ font: 600 13pt "Lora"; margin: 0 0 4mm; text-align: center; }}
.intro p {{ margin: 0 0 2.6mm; font-size: 9.2pt; line-height: 1.45; text-align: justify; hyphens: auto; }}
.intro .howto {{ margin: 5mm auto 0; display: flex; justify-content: center; }}
.intro .iqr {{ display: flex; justify-content: center; margin-bottom: 2.5mm; }}
.qr2 {{ width: 26mm; height: 26mm; }}
.intro .online {{ margin-top: 6mm; text-align: center; font: 8.5pt/1.4 "Fira Sans"; }}
.head {{ text-align: center; margin: 2mm 0 6mm; }}
.head .line {{ justify-content: center; }}
.head .tr {{ text-align: center; border: 0; padding: 0; }}
.keep {{ break-inside: avoid; }}
.sec {{ break-after: avoid; margin: 7mm 0 3mm; text-align: center; }}
.sec .t {{ display: block; font: 600 12pt/1.2 "Lora", "Bitter"; }}
.sec .m {{ display: block; font: italic 8.5pt/1.3 "Lora"; margin-top: 1mm; }}
.sec::after {{ content: ""; display: block; width: 18mm; margin: 2.2mm auto 0; border-top: 0.6pt solid #000; }}
.st {{ display: grid; grid-template-columns: 7mm 1fr; column-gap: 1.5mm; break-inside: avoid; padding: 1.6mm 0 1.8mm; }}
.n {{ font: 600 8.5pt/1 "Lora"; padding-top: 3.2mm; text-align: right; }}
.line {{ display: flex; flex-wrap: wrap; align-items: flex-end; gap: 0.6mm 2.2mm; margin: 0 0 0.6mm; }}
.w {{ display: inline-flex; flex-direction: column; align-items: center; text-align: center; flex: none; }}
.w.pe {{ margin-right: 2.2mm; }}
.wb {{ display: inline-flex; align-items: flex-end; gap: 1.6mm; flex: none; }}
.g {{ font: 7pt/1.15 "Fira Sans", sans-serif; max-width: 30mm; min-width: min-content; margin-bottom: 0.4mm; }}
.r {{ font: {RWEIGHT} 10.6pt/1.2 {RFONT}; white-space: nowrap; }}
.tr {{ font: italic 8.6pt/1.38 "Lora", "Bitter"; margin: 1.2mm 0 0.4mm; padding-left: 2.2mm; border-left: 0.6pt solid #000; }}
.end {{ text-align: center; margin-top: 8mm; font: 14pt "FreeSerif"; }}
.back {{ page: cover; break-before: page; width: 148mm; height: 210mm; position: relative; }}
.back .cv {{ justify-content: center; }}
.back .ik {{ font-size: 26pt; margin: 0 0 12mm; }}
.link {{ display: flex; flex-direction: column; align-items: center; text-align: center; }}
.link .lh {{ font: 600 12pt "Lora"; margin-bottom: 4mm; }}
.qr {{ width: 34mm; height: 34mm; margin-bottom: 4mm; }}
.short {{ font: 600 12.5pt "Fira Sans"; letter-spacing: .01em; margin-bottom: 2mm; }}
.full {{ font: 7.2pt/1.35 "Fira Sans"; max-width: 100mm; word-break: break-all; margin-bottom: 2.5mm; }}
.lsub {{ font: italic 8.5pt "Lora"; }}
.blank {{ page: plain; break-before: page; height: 1px; }}
u{{text-decoration:underline;text-decoration-skip-ink:none;text-underline-offset:.22em;text-decoration-thickness:.07em}}
</style></head><body>
<section class="cover"><div class="frame"></div><div class="cv">
  <div class="ik">{C["sym"]}</div>
  <h1>{esc(C["title"])}</h1>
  <p class="by">{esc(C["by"])}</p>
  {EMBLEM}
  <div class="rule"></div>
  <p class="desc">{C["desc"]}</p>
  <div class="foot">{esc(C["foot"])}</div>
</div></section>
<section class="intro">
  <h2>{esc(C["aboutH"])}</h2>
  {''.join(f'<p>{n}</p>' for n in C["notes"])}
  <div class="online"><div class="iqr">{QR.replace('class="qr"','class="qr2"',1)}</div>{esc(C["online"])}: <b>{esc(SHORT)}</b></div>
</section>
<main>
<div class="head">{head}<p class="tr">{esc(D["headTr"][LANG])}</p></div>
{''.join(body)}
<div class="end">{C["sym"]}</div>
</main>
{'<section class="blank"></section>'*PAD}
<section class="back"><div class="cv"><div class="ik">{C["sym"]}</div>{linkblock}</div></section>
</body></html>'''
open(f'/home/claude/books/{SLUG}-{LANG}.html', 'w').write(doc)
print('ok', SLUG, LANG)
