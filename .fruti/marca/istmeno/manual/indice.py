# Une cada recurso con su id publicado (por huella) y escribe el índice. Uso: indice.py <texto con la respuesta de subida>
import re,json,hashlib,os,sys,datetime
A=os.path.dirname(os.path.abspath(__file__)); S=A+'/../fuentes/sistema'; t=open(sys.argv[1]).read().replace('\\"','"')
ID={h:(i,int(n),c) for i,n,c,h in re.findall(r'"opaque_id":"(\w+)","url":"[^"]+","size_bytes":(\d+),"content_type":"([^"]+)","sha256":"\w+","source_sha256":"(\w+)"',t)}
G=json.load(open(S+'/recursos/grupos.json')); tam={'Logos':'l','Pantallas':'l','Manual':'l','Dibujos':'l','Iconos':'s'}; ag={}; ord_=['Logos','Simbolo','Icono-app','Iconos','Dibujos','Animacion','Pantallas','Manual']
for g in ord_:
    fs={}
    for f in G[g]:
        i,n,c=ID[hashlib.sha256(open(f'{S}/recursos/{g}/{f}','rb').read()).hexdigest()]; fs[f]={'name':f,'blob':i,'size':n,'type':c}
    ag[g]={'name':g,'tile':tam.get(g,'m'),'order':G[g],'files':fs}
at=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
json.dump({'v':3,'layout':'files','createdOnFiles':{'v':1,'at':at},'title':'ISTMEÑO','namespace':'Istmeno','libraries':[],'sections':{},'groups':ord_,'assetGroups':ag,'blobs':{},'docs':{'readme':'project/README.md','sections':[]},'lastChange':{'by':'Claude','at':at,'via':'Claude Code','note':'Primera versión: marca, tokens, 18 componentes y recursos'}},open(S+'/project/design-system.json','w'),ensure_ascii=False,indent=1)
print(sum(len(x['files']) for x in ag.values()))
