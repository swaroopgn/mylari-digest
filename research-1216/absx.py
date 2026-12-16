import re,sys,html
for id in sys.argv[1:]:
    t=open(f'abs_{id}.html').read()
    g=lambda n: [html.unescape(x) for x in re.findall(r'<meta name="%s" content="(.*?)"'%n,t,re.S)]
    print('=====',id,g('citation_title'))
    print('authors:',g('citation_author'))
    print('date:',g('citation_date'), re.findall(r'\[Submitted on ([^\]]*)\]',t))
    print(g('citation_abstract')[0] if g('citation_abstract') else 'NOABS')
