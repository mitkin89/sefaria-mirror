import os,zipfile,json,sys,concurrent.futures as cf
D='/home/claude/sefaria-dl'; R='/home/claude/sefaria-release'
long=json.load(open('/home/claude/sefaria-dl-long/names.json'))
def pack(name,root,extra=()):
    out=os.path.join(R,name)
    with zipfile.ZipFile(out+'.part','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for r,_,fs in sorted(os.walk(root)):
            for f in sorted(fs): p=os.path.join(r,f); z.write(p,os.path.relpath(p,D))
        for src,arc in extra: z.write(src,arc)
    os.replace(out+'.part',out); return name,os.path.getsize(out)
jobs=[]
for top in sorted(os.listdir(D+'/json')):
    ex=[('/home/claude/sefaria-dl-long/'+k,v) for k,v in long.items() if v.startswith(f'json/{top}/')]
    jobs.append(('json-'+top.replace(' ','-')+'.zip',D+'/json/'+top,ex))
jobs+= [('links.zip',D+'/links',()),('schemas.zip',D+'/schemas',()),('misc.zip',D+'/misc',())]
with cf.ProcessPoolExecutor(2) as ex:
    for n,s in ex.map(pack,*zip(*jobs)): print(n,round(s/1e6),'MB',flush=True)
