from pypdf import PdfReader, PdfWriter, Transformation, PageObject
r=PdfReader('/home/claude/jaap/print/jaap_ru_A5.pdf');n=len(r.pages);assert n%4==0
A4W,A4H=841.89,595.28;w=PdfWriter();order=[]
for i in range(n//4):
    order+= [(n-1-2*i,2*i),(2*i+1,n-2-2*i)]
for L,R in order:
    s=PageObject.create_blank_page(width=A4W,height=A4H)
    for idx,x in ((L,0),(R,A4W/2)):
        pg=r.pages[idx];pw,ph=float(pg.mediabox.width),float(pg.mediabox.height);sc=min((A4W/2)/pw,A4H/ph)
        s.merge_transformed_page(pg,Transformation().scale(sc).translate(x+((A4W/2)-pw*sc)/2,(A4H-ph*sc)/2))
    w.add_page(s)
w.write('/home/claude/jaap/print/jaap_ru_booklet_A4.pdf');print('A5 pages',n,'sheets',n//4)
