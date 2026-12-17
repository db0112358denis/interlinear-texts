import subprocess,sys
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
from playwright.sync_api import sync_playwright
def impose(src,dst):
    r=PdfReader(src);n=len(r.pages);assert n%4==0
    A4W,A4H=841.89,595.28;w=PdfWriter();order=[]
    for i in range(n//4): order+=[(n-1-2*i,2*i),(2*i+1,n-2-2*i)]
    for L,R in order:
        s=PageObject.create_blank_page(width=A4W,height=A4H)
        for idx,x in ((L,0),(R,A4W/2)):
            pg=r.pages[idx];pw,ph=float(pg.mediabox.width),float(pg.mediabox.height);sc=min((A4W/2)/pw,A4H/ph)
            s.merge_transformed_page(pg,Transformation().scale(sc).translate(x+((A4W/2)-pw*sc)/2,(A4H-ph*sc)/2))
        w.add_page(s)
    w.write(dst);return n
variants=[a.split(':') for a in (sys.argv[1:] or ['jaap:ru','jaap:en','chalisa:ru','chalisa:en'])]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for t,l in variants:
        slug={'jaap':'jaap-sahib','chalisa':'hanuman-chalisa'}[t]
        def render(pad):
            subprocess.run(['python3','make_book.py',t,l,str(pad)],check=True,capture_output=True)
            pg=b.new_page();pg.goto(f'file:///home/claude/books/{slug}-{l}.html');pg.wait_for_timeout(700)
            out=f'/home/claude/books/{slug}-{l}-A5.pdf';pg.pdf(path=out,prefer_css_page_size=True,print_background=True);pg.close()
            return len(PdfReader(out).pages)
        n=render(0);pad=(-n)%4
        if pad:n=render(pad)
        impose(f'/home/claude/books/{slug}-{l}-A5.pdf',f'/home/claude/books/{slug}-{l}-booklet-A4.pdf')
        print(slug,l,'A5 pages',n,'sheets',n//4,'pad',pad)
    b.close()
