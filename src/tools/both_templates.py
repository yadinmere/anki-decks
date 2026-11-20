import sys, re
page = open(sys.argv[1]).read()
old = (page.replace('<div class="q" dir="rtl">', '<div>').replace('<div class="answer" dir="rtl">', '<div class="answer">')
           .replace('<div class="why" dir="rtl">', '<div class="why">').replace('.q, .answer, .why { direction: rtl; unicode-bidi: isolate; }', ''))
assert old != page
open(sys.argv[2], 'w').write(old)
