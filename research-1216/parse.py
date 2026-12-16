import re,glob,html
seen={}
for f in glob.glob('*.past.html'):
    t=open(f).read()
    parts=re.split(r'<h3>([^<]*)</h3>',t)
    for i in range(1,len(parts),2):
        day=parts[i]; body=parts[i+1]
        for m in re.finditer(r'href ?="/abs/(\d{4}\.\d{4,5})".*?<div class=.list-title mathjax.>\s*<span class=.descriptor.>Title:</span>\s*(.*?)\s*</div>',body,re.S):
            seen.setdefault(m.group(1),(day[:15],html.unescape(re.sub(r'\s+',' ',m.group(2)))))
print(len(seen))
import json; json.dump(seen,open('all.json','w'))
kw=re.compile(r'small|distill|fine-tun|finetun|lora|classif|extract|tagg|taxonom|moderat|metadata|encoder|judge|structured|attribute|label|annotat|compact|lightweight|efficient|calibrat|quantiz|retrieval|e-commerce|product|catalog|content|BERT|SLM|toxic|guard|entity|NER|intent|topic|recommen|document|multimodal|description|caption|evaluation|production|deploy',re.I)
for k,(d,v) in sorted(seen.items()):
    if kw.search(v): print(k,'|',d,'|',v)
