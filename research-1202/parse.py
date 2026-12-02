import re,glob,html
seen={}
for f in glob.glob('*new.html'):
    t=open(f).read()
    for m in re.finditer(r'href ?="/abs/(\d{4}\.\d{4,5})".*?<div class=.list-title mathjax.>\s*<span class=.descriptor.>Title:</span>\s*(.*?)\s*</div>',t,re.S):
        seen[m.group(1)]=html.unescape(re.sub(r'\s+',' ',m.group(2)))
print(len(seen))
kw=re.compile(r'small|distill|fine-tun|finetun|lora|classif|extract|tagg|taxonom|moderat|metadata|encoder|judge|structured|attribute|label|annotat|compact|lightweight|efficient|calibrat|quantiz|retrieval|e-commerce|product|catalog|content understanding|BERT|SLM|toxic|safety guard|guardrail',re.I)
for k,v in sorted(seen.items()):
    if kw.search(v): print(k,v)
