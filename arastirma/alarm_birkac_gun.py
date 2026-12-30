"""ALARM KISA VADE KESFI, T+1..T+10 (30.12.2026, paket211). SALT KESIF: hukum uretmez, zamanlanmaz, Pine/alarm/karneye dokunmaz.
Olcut (sonuctan once yazildi) ve sonuc: raporlar/alarm_kisa_vade_2026-12-30.md. Depo kokunden: python arastirma/alarm_birkac_gun.py
"""
import pandas as pd,numpy as np,json,gzip,glob
D=''
E=pd.read_csv(D+'data/alarm_karne_olaylar.csv'); E['gun']=E.taban_gun
print(len(E),E.gun.min(),E.gun.max()); H=[1,3,5,10]
SAT={'ACIL_CIK','POZ_AZALT','IC_STOP','STOP_KIRILDI'}
def nw(v,g,L):
    d=v.groupby(g).mean().dropna().values
    if len(d)<8: return np.nan
    u=d-d.mean();n=len(d);s=u@u/n
    for l in range(1,min(L,n-1)+1): s+=2*(1-l/(L+1))*(u[l:]@u[:-l])/n
    return d.mean()/np.sqrt(max(s,1e-12)/n)
R=[]
for tur,q in E.groupby('sinyal'):
    if q.rel_T3.notna().sum()<20: continue
    y=-1 if tur in SAT else 1; o=dict(tur=tur,yon=y,n=len(q),hafta=q.gun.nunique())
    for h in H:
        v=q[f'rel_T{h}']*y; o[f'T{h}']=round(v.mean(),2); o[f't{h}']=round(nw(v,q.gun,h),1)
    v=q.rel_T5*y;k=q.gun<'2026-11-01'; o['sek5']=round((q.sek_rel_T5*y).mean(),2); o['dogru3']=round((q.rel_T3.dropna()*y>0).mean()*100); o['kes5']=round(v[k].mean(),2);o['sin5']=round(v[~k].mean(),2); o['ham5']=round((q.T5*y).mean(),2); R.append(o)
print(pd.DataFrame(R).sort_values('n',ascending=False).to_string(index=False))
A=E[~E.sinyal.isin(SAT|{'TASIMA','SEKTOR_ROTASYONU','GUNLUK_OZET'})].sort_values('zaman_utc').drop_duplicates(['gun','sembol']).copy(); A['ay2']=A.gun>='2026-11-01'
nak={h:.39*h*7/5/365*100 for h in H}
print('ILK ALIS',len(A))
for h in H:
    v=A[f'T{h}'].dropna(); r=A[f'rel_T{h}']; print(f'T+{h} n={len(v)} ham {v.mean():+.2f} net {v.mean()-.25:+.2f} nakit {nak[h]:.2f} | rel {r.mean():+.2f} t {nw(r,A.gun,h):+.1f} kesif {r[~A.ay2].mean():+.2f} sinama {r[A.ay2].mean():+.2f} dogru {(r.dropna()>0).mean()*100:.0f}% medyan {r.median():+.2f}')
A['sk']=A.skor0.fillna(A.skor);A['kg']=A.kgs0.fillna(A.kgs);A['rv']=A.relvol0.fillna(A.relvol); A['kay']=A.giris_kaymasi_pct
def sat(ad,q):
    s=f'{ad:16s} n={len(q):4d}'
    for h in(3,5):
        v=q[f'rel_T{h}']; s+=f' | T{h} {v.mean():+.2f} t{nw(v,q.gun,h):+.1f} k{v[~q.ay2].mean():+.2f} s{v[q.ay2].mean():+.2f}'
    print(s)
for c in('sk','kg','rv','kay'):
    q=A.dropna(subset=[c]);u=q.groupby('ay2')[c].rank(pct=True);sat(c+' ust20',q[u>.8]);sat(c+' alt20',q[u<=.2])
for kr,q in A.groupby('karar'):
    if len(q)>=40: sat(str(kr),q)
Z=pd.concat([A[['sk','kg','rv','kay']],pd.get_dummies(A.sinyal).astype(float)],axis=1);tr=~A.ay2;Z=Z.fillna(Z[tr].median());m,sd=Z[tr].mean(),Z[tr].std().replace(0,1);Z=((Z-m)/sd).clip(-4,4).fillna(0)
for h in(3,5):
    y=A[f'rel_T{h}'];ok=y.notna();a,b=Z[tr&ok].values,y[tr&ok].values;w=np.linalg.solve(a.T@a+10*np.eye(a.shape[1]),a.T@(b-b.mean()));te=~tr&ok;p=pd.Series(Z[te].values@w,index=A.index[te]);yt=y[te];q=p>=p.quantile(.8)
    print('MODEL T',h,'egitim',(tr&ok).sum(),'sinama',te.sum(),'IC',round(p.corr(yt,method='spearman'),3),'ust20 brut',round(yt[q].mean(),2),'t',round(nw(yt[q],A.gun[yt[q].index],h),1),'net',round(yt[q].mean()-.25,2),'alt20',round(yt[p<=p.quantile(.2)].mean(),2))
P={}
for f in sorted(glob.glob(D+'data/arsiv/intraday15/*/*/*.json.gz')):
    d=json.load(gzip.open(f));P[d['tarih']]=d['veri']
G=sorted(P)
for hd,st in((.03,.02),(.06,.03)):
    out=[];son=[]
    for g,s,a2 in zip(A.gun,A.sembol,A.ay2):
        if g not in P or G.index(g)+5>=len(G) or not P[g].get(s): continue
        e=P[g][s][-1][4]; r=None;ex=0
        for g2 in G[G.index(g)+1:G.index(g)+6]:
            for b in P[g2].get(s) or []:
                if None in b[1:5]: continue
                if ex==0 and abs(b[1]/e-1)>.2: r='x';break
                ex=b[4]
                if b[3]<=e*(1-st): r=min(b[1]/e-1,-st);break
                if b[2]>=e*(1+hd): r=max(b[1]/e-1,hd);break
            if r is not None: break
        if r=='x' or not ex: continue
        out.append((g,(ex/e-1 if r is None else r)*100, 'h' if r is not None and r>0 else 's' if r is not None else 'z'))
    O=pd.DataFrame(out,columns=['g','r','k']); print(f'hedef +{hd*100:.0f}/-{st*100:.0f}',len(O),'brut',round(O.r.mean(),2),'net',round(O.r.mean()-.25,2),'t',round(nw(O.r,O.g,5),1),O.k.value_counts(normalize=True).round(2).to_dict(),'kesif',round(O.r[O.g<'2026-11-01'].mean(),2),'sinama',round(O.r[O.g>='2026-11-01'].mean(),2))
x=[(P[g]['XU100'][-1][4]) for g in G]; print('XU100 donem',G[0],G[-1],round((x[-1]/x[0]-1)*100,1),'ort 5g',round(np.mean([x[i+5]/x[i]-1 for i in range(len(x)-5)])*100,2))
