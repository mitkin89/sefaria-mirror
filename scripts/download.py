import json,os,subprocess,concurrent.futures as cf,urllib.parse,base64,hashlib,sys
O=json.load(open('/home/claude/work/sxlist/objects.json')); D='/home/claude/sefaria-dl'
def get(it):
    p=os.path.join(D,it['name'])
    if os.path.exists(p) and os.path.getsize(p)==int(it['size']): return 0
    os.makedirs(os.path.dirname(p),exist_ok=True)
    u='https://storage.googleapis.com/sefaria-export/'+urllib.parse.quote(it['name'])
    for _ in range(3):
        r=subprocess.run(['curl','-sf','-o',p+'.part',u])
        if r.returncode==0 and os.path.getsize(p+'.part')==int(it['size']):
            h=base64.b64encode(hashlib.md5(open(p+'.part','rb').read()).digest()).decode()
            if h==it['md5Hash']: os.replace(p+'.part',p); return 0
    return 1
with cf.ThreadPoolExecutor(16) as ex:
    bad=sum(ex.map(get,O))
print('fertig, Fehler:',bad,flush=True)
