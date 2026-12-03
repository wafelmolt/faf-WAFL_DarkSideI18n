import sys,json
from lupa import lua51
L=lua51.LuaRuntime()
src=open(sys.argv[1],encoding='utf-8').read()
L.execute(src)
A=L.globals().AIOpts
out=[]
for i in range(1,len(A)+1):
    o=A[i]; out.append({'key':o.key,'label':o.label,'help':o.help,'value_text':o.value_text,'value_help':o.value_help,
      'values':[ (o['values'][j] if not hasattr(o['values'][j],'keys') else dict(o['values'][j])) for j in range(1,len(o['values'])+1)] if o['values'] else None})
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
for o in out: print(o['key'],'|',o['label'],'|',o['help'],'|',o['value_help'], '|', o['values'] if o['values'] and isinstance(o['values'][0],dict) else '')
