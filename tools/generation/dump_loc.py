import sys,json,re
from lupa import lua51
src=open(sys.argv[1],encoding='utf-8').read()
i=src.index('local S = {'); j=src.index('\n}\n',i)+3
L=lua51.LuaRuntime(unpack_returned_tuples=True)
S=L.execute(src[i:j]+'\nreturn S')
order=re.findall(r'^\s{4}([A-Za-z0-9_]+)\s*=\s*\{',src[i:j],re.M)
out=[]
for k in order:
    e=S[k]
    if e is None: continue
    en=e['en']; ru=e['ru']
    out.append([k,en,ru])
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(out), len(set(order)))
