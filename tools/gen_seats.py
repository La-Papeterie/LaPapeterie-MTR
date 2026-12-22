"""Trouve les sieges de tous les vehicules MTR a partir de la geometrie de leurs modeles (numpy requis).

Les noms des pieces ne suffisent pas (beaucoup d'interieurs sont d'un seul bloc) : on cherche une assise plate,
0,25 a 0,80 m au-dessus d'un sol, degagee au-dessus et devant, avec un dossier derriere.

    PACK=<dossier mods/>  python tools/gen_seats.py lot0.json 0 8     (lots 0 a 7, a lancer en parallele)
    python tools/gen_seats.py merge lot*.json                         (ecrit vehicle_seats.json, Forge et Fabric)

A relancer quand un pack de vehicules est ajoute ou mis a jour. PACK doit contenir les jars MTR et ses packs.
"""
import zipfile,json,re,sys,glob,math,os,collections,numpy as np
C=os.path.join(os.environ.get("PACK","mods"),"")
R=16 # voxels par metre
idx=None
def index():
    global idx
    if idx is None:
        idx={}
        for f in sorted(glob.glob(C+"*.jar"),key=lambda f:not 'MTR-fabric' in f):
            if re.search(r"(?i)mtr",f):
                z=zipfile.ZipFile(f)
                for n in z.namelist():
                    if n.startswith('assets/'): idx[n]=z
    return idx
def rd(p,ext):
    ns,q=p.split(":",1) if ":" in p else ("minecraft",p)
    if not q.endswith('.'+ext): q+='.'+ext
    i=index(); n=f"assets/{ns}/{q}"
    return i[n].read(n).decode('utf-8-sig',errors='replace') if n in i else None
def rot(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    X=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);Y=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);Z=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return Z@Y@X
def g3(o,k):
    v=o.get(k) or []
    return [float(v[i]) if i<len(v) else 0. for i in range(3)]
FACES=[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)]
def bb(path,yoff):
    """nom de groupe -> (n,4,3) quads en espace modele MTR (metres)"""
    s=rd(path,'bbmodel')
    if not s: return {}
    d=json.loads(s); els={e['uuid']:e for e in d.get('elements',[])}
    groups=list(d.get('groups',[])); 
    out=[dict(g,children=list(g.get('children',[]))) for g in groups if isinstance(g,dict)]
    for o in d.get('outliner',[]):
        if not isinstance(o,dict): continue
        m=[g for g in out if g.get('uuid') and g.get('uuid')==o.get('uuid')]
        if m: 
            for g in m: g['children']+=o.get('children',[])
        else: out.append(o)
    # groupes imbriques du format recent : nom/origine ranges dans "groups"
    res={}
    for g in out:
        qs=[]
        def walk(n,prev):
            o=g3(n,'origin')
            t=[(o,[0,0,0])] if prev is None else [([a-b for a,b in zip(o,g3(prev,'origin'))],g3(n,'rotation'))]
            for c in n.get('children',[]):
                if isinstance(c,str):
                    e=els.pop(c,None)
                    if e and 'from' in e: qs.append(cube(e,t,yoff))
                elif isinstance(c,dict): walk(c,n)
        walk(g,None)
        if qs: res[g.get('name','')]=np.concatenate(qs)
    return res
def cube(e,t,yoff):
    f,to,o=g3(e,'from'),g3(e,'to'),g3(e,'origin')
    M=np.eye(3);T=np.zeros(3);comb=np.zeros(3);off=yoff*16
    for (og,r) in t+[(o,g3(e,'rotation'))]:
        p=np.array([-og[0],-og[1],og[2]])
        T=T+M@(p-comb-np.array([0,off,0])); off=0; comb=comb+p
        M=M@rot(math.radians(-r[0]),math.radians(-r[1]),math.radians(r[2]))
    sz=np.array([math.floor(to[i]-f[i]+.5) for i in range(3)],float); inf=float(e.get('inflate',0) or 0)
    a=np.array([-to[0]+o[0],-to[1]+o[1],f[2]-o[2]])
    lo,hi=a-inf,a+sz+inf
    v=np.array([[ (hi if i&4 else lo)[0],(hi if i&2 else lo)[1],(hi if i&1 else lo)[2]] for i in range(8)])
    v=(v@M.T+T)/16
    return v[np.array(FACES)]
def obj(path):
    s=rd(path,'obj')
    if not s: return {}
    V=[];G={};cur='default'
    for l in s.splitlines():
        if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
        elif l[:2] in('g ','o '): cur=l[2:].strip()
        elif l.startswith('f '):
            i=[int(t.split('/')[0]) for t in l.split()[1:]]; i=[k-1 if k>0 else len(V)+k for k in i]
            for k in range(1,len(i)-1,2):
                G.setdefault(cur,[]).append([i[0],i[k],i[k+1],i[min(k+2,len(i)-1)]])
    V=np.array(V)*[1,-1,-1] if V else np.zeros((0,3))
    return {k:V[np.array(q)] for k,q in G.items()}
def car(v):
    models=v['models']
    solid=[];floors=[]
    for m in models:
        ps=rd(m['modelPropertiesResource'],'json') ; ds=rd(m['positionDefinitionsResource'],'json')
        if not ps or not ds: continue
        P=json.loads(ps);D={d.get('name',''):d for d in json.loads(ds).get('positionDefinitions',[])}
        yo=float(P.get('modelYOffset',0) or 0); isobj=m['modelResource'].endswith('.obj')
        if m['modelResource'].split('.')[-1] in('mqo','mqoz'): continue
        parts=obj(m['modelResource']) if isobj else bb(m['modelResource'],yo)
        for p in P.get('parts',[]) or [{'names':list(parts),'positionDefinitions':['']}]:
            ty=str(p.get('type','NORMAL')).upper(); cond=str(p.get('condition','NORMAL')).upper()
            if ty not in('DISPLAY','FLOOR','DOORWAY'): ty='NORMAL'
            if ty not in('NORMAL','FLOOR') or (ty=='FLOOR' and isobj) or cond in('AT_DEPOT','ON_ROUTE_BACKWARDS','DOORS_OPENED') or cond.startswith('CHRISTMAS'): continue
            for dn in p.get('positionDefinitions',[]):
                d=D.get(dn)
                if not d: continue
                for fl in(0,1):
                    for q in d.get('positionsFlipped' if fl else 'positions',[]) or []:
                        x,y,z=[float(q.get(k,0) or 0)/16 for k in 'xyz']
                        for n in p.get('names',[]):
                            if n not in parts or 'christmas' in n.lower(): continue
                            w=parts[n].copy()
                            if ty=='FLOOR':
                                L=np.stack([-w[...,0],-w[...,1],-w[...,2]],-1)
                                s=-1 if fl else 1
                                # boite : addBox(positions) ; les boites de sol ne suivent pas la meme regle de signe que le rendu
                                for i in range(0,len(L),6):
                                    b=L[i:i+6].reshape(-1,3); b=np.stack([s*b[:,0]+(-x if fl else x),b[:,1]+y,-s*b[:,2]+z],-1)
                                    floors.append((*b.min(0),*b.max(0)))
                                continue
                            if isobj:
                                w=w+[(-x if fl else x),y-yo,z]
                                if fl: w=w*[-1,1,-1]
                            else:
                                if fl: w=w*[-1,1,-1]
                                w=w+[(-x if fl else x),y,z]
                            w=w*[-1,-1,1]
                            solid.append(w)
    f=lambda a:np.concatenate(a) if a else np.zeros((0,4,3))
    declared=bool(floors)
    if not floors: # sol par defaut de MTR (VehicleResource)
        w=float(v.get('width',1))/2+.25;y=1+float(v.get('legacyRiderOffset',0) or 0);z=float(v.get('length',1))/2-.5
        floors=[(-w,y,-z,w,y,z)]
    return f(solid),np.array(floors).reshape(-1,6),declared
def sample(q,step=1/24):
    out=[];nor=[]
    a=q[:,1]-q[:,0];b=q[:,3]-q[:,0]
    n=np.cross(a,b);ln=np.linalg.norm(n,axis=1)
    bad=ln<1e-9; b2=q[:,2]-q[:,0]; n[bad]=np.cross(a,b2)[bad]; ln=np.linalg.norm(n,axis=1)
    ok=ln>1e-9; q=q[ok];n=n[ok]/ln[ok,None]
    e1=np.maximum(np.linalg.norm(q[:,1]-q[:,0],axis=1),np.linalg.norm(q[:,2]-q[:,3],axis=1))
    e2=np.maximum(np.linalg.norm(q[:,3]-q[:,0],axis=1),np.linalg.norm(q[:,2]-q[:,1],axis=1))
    k1=np.minimum(np.ceil(e1/step).astype(int)+1,900);k2=np.minimum(np.ceil(e2/step).astype(int)+1,900)
    for i in range(len(q)):
        u=np.linspace(0,1,k1[i])[:,None,None];v=np.linspace(0,1,k2[i])[None,:,None]
        p=((1-u)*(1-v)*q[i,0]+u*(1-v)*q[i,1]+u*v*q[i,2]+(1-u)*v*q[i,3]).reshape(-1,3)
        out.append(p);nor.append(np.full(len(p),abs(n[i,1])))
    return (np.concatenate(out),np.concatenate(nor)) if out else (np.zeros((0,3)),np.zeros(0))
def clean(seats,declared):
    """ecarte tables, tablettes, marches et comptoirs : dans le doute, pas de siege"""
    out=[]
    seats=[s for s in seats if abs(s[0])<1.45]
    for s in seats:
        x,y,z,d,h=s
        level=[t for t in seats if abs((t[1]-t[4])-(y-h))<.03]
        usual=collections.Counter(round(t[4]*20)/20 for t in level).most_common(1)[0][0]
        if h>usual+.12 or (declared and h<usual-.12): continue
        if declared and (h>.72 or (h<.3 and any(t[4]>=.3 for t in seats)) or (h>.6 and len(level)<4)): continue
        near=[t for t in seats if t is not s and abs(t[1]-y)<.15 and math.hypot(t[0]-x,t[2]-z)<1.3]
        if len(near)>=2 and all((t[3]<2)!=(d<2) for t in near):
            # bout de banquette tourne vers son panneau lateral : meme sens que ses voisins, sinon table
            if len({t[3] for t in near})>1 or any(abs(t[1]-y)>.03 for t in near): continue
            d=near[0][3]
        out.append((x,y,z,d,h))
    return out
def find(vehicle):
    q,fl,declared=car(vehicle)
    if not len(q) or not len(fl): return None
    q=q[(q[...,1].max(1)>fl[:,4].min()-.4)&(q[...,1].min(1)<fl[:,4].max()+2.7)]
    p,ny=sample(q)
    lo=np.array([-1.9,fl[:,4].min()-.3,fl[:,2].min()-1.5]);hi=np.array([1.9,fl[:,4].max()+2.6,fl[:,5].max()+1.5])
    m=((p>lo)&(p<hi-1/R)).all(1);p=p[m];ny=ny[m]
    n=np.ceil((hi-lo)*R).astype(int)
    v=((p-lo)*R+1e-4).astype(int)
    occ=np.zeros(n,bool);occ[v[:,0],v[:,1],v[:,2]]=True
    up=np.zeros(n,bool);u=v[ny>.9];up[u[:,0],u[:,1],u[:,2]]=True
    seats=[]
    for y0 in sorted(set(np.round(fl[:,4],2))):
        near=np.zeros((n[0],n[2]),bool)
        for b in fl[np.abs(fl[:,4]-y0)<.02]:
            a=np.floor((b[[0,2]]-lo[[0,2]]-.8)*R).astype(int).clip(0);c=np.ceil((b[[3,5]]-lo[[0,2]]+.8)*R).astype(int).clip(0)
            near[a[0]:c[0],a[1]:c[1]]=True
        for k in range(int((y0+.25-lo[1])*R),int((y0+.80-lo[1])*R)+1):
            if k<2 or k+22>=n[1]: continue
            lay=up[:,k]&near
            if lay.sum()<20: continue
            flat=(up[:,k-1]|up[:,k]|up[:,k+1])&near
            A=[flat,lay,occ[:,k+3:k+9].mean(1),occ[:,k+2:k+13].any(1),occ[:,k+17:k+23].any(1),occ[:,k-2:k+3].any(1)]
            for d in range(4): # 0:+z 1:-z 2:+x 3:-x (sens du regard)
                def V(a):
                    a=a if d<2 else np.swapaxes(a,0,-1)
                    return a if d%2==0 else a[...,::-1]
                F,Lk,hiocc,clr,tall,leg=map(V,A)
                W,D=F.shape
                S=6
                if D<20: continue
                cs=lambda a:np.concatenate([np.zeros((W,1)),np.cumsum(a,1)],1)
                def win(a,o,l): # moyenne sur [i+o,i+o+l[
                    c=cs(a.astype(float));i=np.arange(D);s=np.clip(i+o,0,D);e=np.clip(i+o+l,0,D);return (c[:,e]-c[:,s])/l
                hmax=np.max([np.pad(hiocc,((0,0),(3,5)))[:,3+o:3+o+D] for o in range(-3,2)],0)
                tl=np.max([np.pad(tall,((0,0),(3,5)))[:,3+o:3+o+D] for o in range(-3,2)],0)
                ok=(win(F,0,S)>.8)&(win(Lk,0,S)>.5)&(win(clr,2,S-1)<=.21)&(hmax>.6)&(win(leg,S+2,4)<=.5)
                sc=win(F,0,S)+.5*hmax+.3*(~tl.astype(bool))-.3*win(leg,S+2,4)
                sc=np.where(ok,sc,0)
                for dp in np.flatnonzero(ok[:,:D-S].any(0)):
                    col=ok[:,dp]
                    w=0;col=col.tolist()
                    while w<W:
                        if not col[w]: w+=1;continue
                        e=w
                        while e<W and (col[e] or (e+1<W and col[e+1])): e+=1
                        ln=(e-w)/R
                        if ln>=.31:
                            c=max(1,int(ln/.43+.15))
                            for j in range(c):
                                wc=w+(j+.5)*(e-w)/c
                                a0,a1=int(wc-2),int(wc+3)
                                s=sc[max(0,a0):a1,dp].mean()
                                dc=dp+S/2+.5; 
                                if d%2: dc=D-dc
                                x,z=(wc,dc) if d<2 else (dc,wc)
                                seats.append((s+min(ln,.5),x/R+lo[0],k,z/R+lo[2],d,y0))
                        w=e+1
    keep=[]
    if seats:
        A=np.array(seats);A=A[np.argsort(-A[:,0],kind='stable')]
        while len(A):
            t=A[0];keep.append((t[0],t[1],int(t[2]),t[3],int(t[4]),t[5]))
            A=A[(np.hypot(A[:,1]-t[1],A[:,3]-t[3])>=.355)|(abs(A[:,2]-t[2])>12)]
    res=[]
    P=p[ny>.9];P=P[np.argsort(P[:,2])]
    for s in keep:
        i,j=np.searchsorted(P[:,2],[s[3]-.15,s[3]+.15]);p=P[i:j]
        m=(np.abs(p[:,0]-s[1])<.15)&(np.abs((p[:,1]-lo[1])*R-s[2]-.5)<1.6)
        h=float(np.percentile(p[m,1],90)) if m.any() else s[2]/R+lo[1]
        # une marche d'escalier est un sol, pas une assise
        if ((fl[:,4]>h-.22)&(fl[:,4]<h+.15)&(fl[:,0]<s[1]+.35)&(fl[:,3]>s[1]-.35)&(fl[:,2]<s[3]+.35)&(fl[:,5]>s[3]-.35)).any(): continue
        res.append((round(float(s[1]),3),round(h,3),round(float(s[3]),3),s[4],round(float(h-s[5]),2)))
    return clean(res,declared)
def vehicles():
    out=[]
    for f in sorted(glob.glob(C+"*.jar")):
        if not re.search(r"(?i)mtr",f): continue
        z=zipfile.ZipFile(f)
        if 'assets/mtr/mtr_custom_resources.json' in z.namelist():
            for v in json.loads(z.read('assets/mtr/mtr_custom_resources.json').decode('utf-8-sig')).get('vehicles',[]): out.append((os.path.basename(f),v))
    return out
def key(v): return json.dumps([v.get('width'),v.get('length'),v.get('legacyRiderOffset')]+[[m.get(k) for k in('modelResource','modelPropertiesResource','positionDefinitionsResource')] for m in v.get('models',[])])
def job(a):
    try: return a[0],find(a[1])
    except Exception as e:
        import traceback; return a[0],'ERR '+traceback.format_exc()[-300:]
def merge(files):
    """rassemble les lots en un seul fichier ; les dispositions identiques ne sont ecrites qu'une fois"""
    layouts=[];num={};vehicles={}
    for f in files:
        for _,_,vid,r in json.load(open(f)):
            if isinstance(r,str): raise SystemExit(vid+' '+r)
            if not r: continue
            k=json.dumps(sorted(s[:4] for s in r),separators=(',',':'))
            if k not in num: num[k]=len(layouts);layouts.append(k)
            vehicles[vid]=num[k]
    text='{"layouts":[\n'+',\n'.join(layouts)+'\n],"vehicles":'+json.dumps(dict(sorted(vehicles.items())),separators=(',',':'))+'}\n'
    for d in('src','fabric/src'):
        open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',d,'main/resources/assets/lapapeterie_mtr/vehicle_seats.json'),'w',encoding='utf8',newline='\n').write(text)
    print(len(vehicles),'vehicules',len(layouts),'dispositions',sum(len(json.loads(l)) for l in layouts),'sieges')
if __name__=='__main__':
    if sys.argv[1]=='merge': merge(sys.argv[2:]);sys.exit()
    n,N=int(sys.argv[2]),int(sys.argv[3])
    vs=vehicles();u={}
    for f,v in vs: u.setdefault(key(v),v)
    u=dict(list(u.items())[n::N]);r=dict(map(job,u.items()))
    json.dump([[f,v['transportMode'],v['id'],r[key(v)]] for f,v in vs if key(v) in u],open(sys.argv[1],'w'))
