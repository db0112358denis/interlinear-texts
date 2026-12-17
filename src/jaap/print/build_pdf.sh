set -e
cd /home/claude/jaap/print
python3 make_html.py 0 >/dev/null
python3 render.py $PWD/book.html /tmp/b0.pdf
PAD=$(python3 -c "import pypdf;print((-len(pypdf.PdfReader('/tmp/b0.pdf').pages))%4)")
python3 make_html.py $PAD >/dev/null
python3 render.py $PWD/book.html $PWD/jaap_ru_A5.pdf
python3 impose.py
