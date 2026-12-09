import re,glob,html
seen={}
for f in glob.glob('*.past.html'):
    t=open(f).read()
    for m in re.finditer(r'href ?="/abs/(\d{4}\.\d{4,5})".*?<div class=.list-title mathjax.>\s*<span class=.descriptor.>Title:</span>\s*(.*?)\s*</div>',t,re.S):
        seen[m.group(1)]=html.unescape(re.sub(r'\s+',' ',m.group(2)))
print(len(seen))
kw=re.compile(r'small|distill|fine-tun|finetun|lora|classif|extract|tagg|taxonom|moderat|metadata|encoder|judge|structured|attribute|label|annotat|compact|lightweight|calibrat|quantiz|e-commerce|product|catalog|content understanding|BERT|SLM|toxic|guard|deploy|production|industr',re.I)
old=set(re.findall(r'\d{4}\.\d{5}',open('../research-1202/cand.txt').read()))
for k,v in sorted(seen.items()):
    if kw.search(v) and k not in old: print(k,v)
