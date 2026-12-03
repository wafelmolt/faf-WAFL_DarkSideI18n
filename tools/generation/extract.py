import sys, os, re, json
CYR = re.compile(r'[Ѐ-ӿ]')
def strings(src, bp=False):
    i=0; n=len(src); line=1; out=[]
    while i<n:
        c=src[i]
        if c=='\n': line+=1; i+=1; continue
        if src.startswith('--',i) or (bp and c=='#'):
            j = i+2 if c=='-' else i+1
            m = re.match(r'\[(=*)\[', src[j:]) if c=='-' else None
            if m:
                end=']'+m.group(1)+']'; k=src.find(end,j); k = n if k<0 else k+len(end)
            else:
                k=src.find('\n',i); k = n if k<0 else k
            line+=src.count('\n',i,k); i=k; continue
        if c in '"\'':
            j=i+1; buf=[]
            while j<n and src[j]!=c:
                if src[j]=='\\': buf.append(src[j:j+2]); j+=2; continue
                if src[j]=='\n': break
                buf.append(src[j]); j+=1
            out.append((line,''.join(buf),c)); i=j+1; continue
        m=re.match(r'\[(=*)\[', src[i:i+10])
        if m:
            end=']'+m.group(1)+']'; s=i+len(m.group(0)); k=src.find(end,s); k = n if k<0 else k
            out.append((line,src[s:k],'[[')); line+=src.count('\n',i,k); i=k+len(end); continue
        i+=1
    return out
root=sys.argv[1]; res=[]
for dp,dn,fn in os.walk(root):
    for f in fn:
        if not f.endswith(('.lua','.bp')): continue
        p=os.path.join(dp,f)
        try: src=open(p,encoding='utf-8',errors='replace').read()
        except: continue
        for ln,s,q in strings(src, f.endswith('.bp')):
            if CYR.search(s): res.append({'file':os.path.relpath(p,root),'line':ln,'s':s,'q':q})
json.dump(res,sys.stdout,ensure_ascii=False,indent=0)
