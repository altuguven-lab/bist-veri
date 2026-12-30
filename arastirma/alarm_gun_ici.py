"""ALARM KISA VADE KESFI, gun ici (30.12.2026, paket211). SALT KESIF: hukum uretmez, zamanlanmaz, Pine/alarm/karneye dokunmaz.
Olcut (sonuctan once yazildi) ve sonuc: raporlar/alarm_kisa_vade_2026-12-30.md. Depo kokunden: python arastirma/alarm_gun_ici.py
"""
import json,gzip,glob,datetime as dt,numpy as np,pandas as pd,sys
D=''
P={}
for p in sorted(glob.glob(D+'data/arsiv/intraday15/*/*/*.json.gz')):
    d=json.load(gzip.open(p)); P[d['tarih']]=d['veri']
gun=sorted(P); print(len(gun),gun[0],gun[-1],len(P[gun[-1]]),[k for k in P[gun[-1]] if k.startswith('X')])
F={}  # gun -> {s: df dict}
for g in gun:
    F[g]={s:{b[0]:b[1:] for b in v if None not in b[1:5]} for s,v in P[g].items() if v}
HS=[s for s in P[gun[-1]] if not s.startswith('X')]
def ew(g,t0,t1o):   # acilis t0 -> kapanis t1o
    r=[F[g][s][t1o][3]/F[g][s][t0][0]-1 for s in F[g] if not s.startswith('X') and t0 in F[g][s] and t1o in F[g][s]]
    return np.mean(r) if len(r)>=20 else np.nan
ewc={}
def EW(*k):
    if k not in ewc: ewc[k]=ew(*k)
    return ewc[k]
add=lambda t,m:(lambda x:f'{x//60:02d}:{x%60:02d}')(int(t[:2])*60+int(t[3:])+m)
ev=[];gor=set()
fl=lambda x:pd.to_numeric(x,errors='coerce')
al=[]
for p in sorted(glob.glob(D+'data/arsiv/tv_alerts_*.json')):
    al+=[r for r in json.load(open(p))['sinyaller'] if str(r.get('interval'))=='15']
def z(r):
    if r.get('eventId'):
        try: return dt.datetime.fromisoformat(r['eventId'].split('|')[-1].replace('Z','+00:00')).replace(tzinfo=None)+dt.timedelta(hours=3,minutes=15)
        except Exception: pass
    return dt.datetime.fromisoformat(r['zaman_utc'].replace('Z','+00:00')).replace(tzinfo=None)+dt.timedelta(hours=3)
al=[(z(r),r) for r in al]; al.sort(key=lambda x:x[0])
kapsam=0
for t,r in al:
    g=t.date().isoformat(); s=r['sembol']; k=(g,s,r['sinyal'])
    if r['sinyal'] in('GUNLUK_OZET','?') or 'TEST' in r['sinyal'] or k in gor or g not in F or s not in F[g]: continue
    b=F[g][s]; m=t.minute//15*15; t0=f'{t.hour:02d}:{m:02d}'
    if t0 not in b or t0>'17:15': continue
    gor.add(k); T=sorted(b); son='17:45' if '17:45' in b else T[-1]
    e=b[t0][0]; fy=fl(r.get('fiyat'))
    x=dict(gun=g,s=s,tur=r['sinyal'],t=t0,e=e,sapma=fy/e-1,karar=r.get('karar'),sema=r.get('schemaVersion'))
    for n in('skor','kgs','relvol','rejim','skor0','kgs0','relvol0'): x[n]=fl(r.get(n))
    for ad,mm in(('30dk',15),('1s',45),('2s',105)):
        q=add(t0,mm)
        if q in b: x[ad]=b[q][3]/e-1; x[ad+'_g']=x[ad]-EW(g,t0,q)
    x['kap']=b[son][3]/e-1; x['kap_g']=x['kap']-EW(g,t0,son)
    sonra=[b[q] for q in T if q>=t0]
    x['mfe']=max(q[1] for q in sonra)/e-1; x['mae']=min(q[2] for q in sonra)/e-1
    for h,st in((.01,.01),(.02,.01)):
        y=None
        for q in sonra:
            if q[2]<=e*(1-st): y=-st;break
            if q[1]>=e*(1+h): y=h;break
        x[f'hs{int(h*100)}']=x['kap'] if y is None else y
    onc=[b[q] for q in T if q<t0]
    x['gi']=e/onc[0][0]-1 if onc else 0; x['pi']=EW(g,T[0],add(t0,-15)) if onc else 0; x['saat']=int(t0[:2])+int(t0[3:])/60
    ev.append(x)
E=pd.DataFrame(ev); E=E[(E.sapma.abs()<.03)]
print(len(E),E.gun.min(),E.gun.max(),E.gun.nunique())
def ts(v,g):
    d=v.groupby(g).mean().dropna(); return d.mean()/(d.std(ddof=1)/np.sqrt(len(d))) if len(d)>4 else np.nan
SAT={'ACIL_CIK','POZ_AZALT','IC_STOP','STOP_KIRILDI'}
R=[]
for tur,q in E.groupby('tur'):
    if len(q)<20: continue
    y=-1 if tur in SAT else 1; k=q.gun<'2026-11-01'
    o=dict(tur=tur,yon=y,n=len(q))
    for h in('30dk','1s','2s','kap'):
        v=q[h+'_g']*y*100; o[h]=round(v.mean(),3); o['t_'+h]=round(ts(v,q.gun),1)
    o['dogru%']=round((q.kap_g*y>0).mean()*100); o['ham_kap']=round(q.kap.mean()*100*y,2)
    o['kesif']=round((q.kap_g[k]*y).mean()*100,2); o['sinama']=round((q.kap_g[~k]*y).mean()*100,2)
    o['hs1']=round(q.hs1.mean()*100,2); o['hs2']=round(q.hs2.mean()*100,2); o['mfe']=round(q.mfe.median()*100,2); o['mae']=round(q.mae.median()*100,2)
    R.append(o)
pd.set_option('display.width',250,'display.max_columns',40); print(pd.DataFrame(R).sort_values('n',ascending=False).to_string(index=False))
E['ay2']=E.gun>='2026-11-01'; A=E[~E.tur.isin(SAT|{'TASIMA','SEKTOR_ROTASYONU'})].sort_values(['gun','t']).drop_duplicates(['gun','s']).copy()
print('\nALIS alarmi: hisse-gun basina ilk',len(A))
def sat(ad,q):
    v=q.kap_g*100; k=~q.ay2
    print(f"{ad:34s} n={len(q):4d} fark {v.mean():+.3f} (t {ts(v,q.gun):+.1f}) kesif {v[k].mean():+.3f} sinama {v[~k].mean():+.3f} | ham net {q.kap.mean()*100-.25:+.3f} dogru%{(v>0).mean()*100:.0f}")
sat('tumu',A)
for a,b in((9,11),(11,13),(13,15),(15,17.5)): sat(f'saat {a}-{b}',A[(A.saat>=a)&(A.saat<b)])
for kr,q in A.groupby('karar'):
    if len(q)>=40: sat('karar '+str(kr),q)
A['sk']=A.skor0.fillna(A.skor); A['rv']=A.relvol0.fillna(A.relvol); A['kg']=A.kgs0.fillna(A.kgs)
for c in('sk','kg','rv','gi'):
    q=A.dropna(subset=[c]); u=q.groupby(q.ay2)[c].rank(pct=True); sat(c+' ust %20',q[u>.8]); sat(c+' alt %20',q[u<=.2])
sat('endeks gunici +',A[A.pi>0]); sat('endeks gunici -',A[A.pi<=0])
u=A.sort_values('gun').groupby(['gun','s']).size()
cok=E[~E.tur.isin(SAT)].groupby(['gun','s']).tur.nunique()
# model
X=['sk','kg','rv','rejim','gi','pi','saat']; M=A.copy()
D1=pd.get_dummies(M.tur).astype(float); Z=pd.concat([M[X],D1],axis=1); tr=~M.ay2
mu=Z[tr].median(); Z=Z.fillna(mu); m,sd=Z[tr].mean(),Z[tr].std().replace(0,1).fillna(1); Z=((Z-m)/sd).clip(-4,4).fillna(0)
for hed in('kap_g','1s_g'):
    ok=M[hed].notna(); a_,b_=Z[tr&ok].values,M.loc[tr&ok,hed].values
    w=np.linalg.solve(a_.T@a_+10*np.eye(a_.shape[1]),a_.T@(b_-b_.mean())); te=~tr&ok; p=pd.Series(Z[te].values@w,index=M.index[te]); y=M.loc[te,hed]
    q=p>=p.quantile(.8); print('MODEL',hed,'egitim',(tr&ok).sum(),'sinama',te.sum(),'IC',round(p.corr(y,method='spearman'),3),'| ust %20 brut',round(y[q].mean()*100,3),'t',round(ts(y[q],M.gun[y[q].index]),1),'net',round(y[q].mean()*100-.25,3),'alt %20',round(y[p<=p.quantile(.2)].mean()*100,3))
# alarmsiz iki kalip
rows=[]
for g in gun:
    for s in HS:
        b=F[g].get(s,{})
        if all(t in b for t in('10:00','10:15','10:30','17:15','17:30','17:45','17:00')):
            rows.append((g,s,b['10:15'][3]/b['10:00'][0]-1,b['17:45'][3]/b['10:30'][0]-1,b['17:00'][0]/b['10:00'][0]-1,b['17:45'][3]/b['17:00'][0]-1,(max(v[1] for v in b.values())/min(v[2] for v in b.values())-1)))
W=pd.DataFrame(rows,columns=['gun','s','ilk','kalan','gunb','son','aralik']); print('\nhisse-gun',len(W),'medyan gun ici aralik %',round(W.aralik.median()*100,2))
for a,b,ad in(('ilk','kalan','ilk 30 dk liderleri -> kapanis'),('gunb','son','gunun liderleri -> son 1 saat')):
    x=W.copy(); x[b]-=x.groupby('gun')[b].transform('mean'); r=x.groupby('gun')[a].rank(pct=True)
    for q,n in((r>.8,'ust %20'),(r<=.2,'alt %20')):
        v=x[b][q]*100; k=x.gun[q]<'2026-11-01'; print(f"{ad} {n}: {v.mean():+.3f} t {ts(v,x.gun[q]):+.1f} kesif {v[k].mean():+.3f} sinama {v[~k].mean():+.3f}")
sdg=A.groupby('gun').kap_g.mean().std()*100; print('gunluk sepet std',round(sdg,2),'0,25 net icin gun (t=3)',round((3*sdg/.25)**2))
print('+2/-1 basabas isabet', round((1+.25)/(3)*100,1),'gerceklesen', {t:round((E[E.tur==t].hs2>=.02-1e-9).mean()*100) for t in('P3_SKOR_AL','P4_HAZIRLIK','P2_ADAY')}, 'stop',{t:round((E[E.tur==t].hs2<=-.01+1e-9).mean()*100) for t in('P3_SKOR_AL','P4_HAZIRLIK','P2_ADAY')})
print('gunde alarm veren hisse', round(len(A)/A.gun.nunique(),1))
