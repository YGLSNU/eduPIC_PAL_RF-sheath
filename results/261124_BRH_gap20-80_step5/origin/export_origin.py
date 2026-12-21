"""Export the 261124 BRH figures as numerical Excel worksheets. Read-only on solver files.
Usage: python export_origin.py RESULTS/261124_BRH_gap20-80_step5 NEW_DIRECTORY
Python 3.11+, numpy, pandas, xlsxwriter. Run on the complete GitHub result tree.
"""
from __future__ import annotations
import argparse, csv, datetime, gzip, hashlib, io, json, math, os, sys, zipfile
from pathlib import Path
from contextlib import ExitStack
from collections import defaultdict
import numpy as np
import pandas as pd
import xlsxwriter
from xlsxwriter.utility import xl_col_to_name

RUN = '261124_BRH_gap20-80_step5'
FREQ, WEIGHT, AREA, E_CHARGE = 13.56e6, 112000., 1.e-4, 1.60217662e-19
GAPS = list(range(20,81,5))
MEASURED = GAPS[2:]
BASE = 'https://github.com/YGLSNU/eduPIC_PAL_RF-sheath/blob/results/20mTorr-topRF/results/'+RUN+'/'
NAVY, TEAL, GOLD = '#14344D','#006E6B','#944619'
PLUM, INK = '#574578','#1B3B4A'
SHORT='0.0#############'
SCI='0.00000000000000E+00'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def table(p): return pd.read_csv(p, float_precision='round_trip')
def packed(d): return zipfile.ZipFile(next(d.glob('*_core.zip')))
def load(z,key): return np.loadtxt(z.open(key+'.dat'),ndmin=2)
def logview(a): return np.where(a>0,a,np.nan)
def scaled_work(raw,g,duration):
    dx=g*.001/(len(raw)-1)
    p=raw*WEIGHT*E_CHARGE/(AREA*dx*(duration/200))
    p[[0,-1]]*=2
    return p
def payload(d,names):
    """Read selected original ZIP members, checking multipart contents against source manifests."""
    # Several folders also retain older, partial single ZIPs.
    # Only the archives named by the current report belong to the plotted measurement.
    files=[d/q['path'] for q in read(d/'report.json')['downloads'] if '_BRH_data' in q['path'] and q['path'].endswith('.zip')]
    with ExitStack() as ctx:
        zs=[ctx.enter_context(zipfile.ZipFile(f)) for f in files]
        man=json.loads(zs[0].read('payload_manifest.json'))
        assert set(man['archives'])=={f.name for f in files}
        assert all(json.loads(z.read('payload_manifest.json'))==man for z in zs)
        parts={name:z for z in zs for name in z.namelist() if name not in ('payload_manifest.json','ARCHIVE_README.txt','reassemble_brh.py')}
        out={}
        for key in names:
            rec=man['files'][key]
            raw=b''.join(parts[t['path']].read(t['path']) for t in rec['parts'])
            assert len(raw)==rec['bytes'] and hashlib.sha256(raw).hexdigest()==rec['sha256'],(d,key)
            if key.endswith('.npy'): out[key]=np.load(io.BytesIO(raw),allow_pickle=False)
            elif key.endswith('.npz'):
                with np.load(io.BytesIO(raw),allow_pickle=False) as a: out[key]={k:a[k] for k in a.files}
            elif key.endswith('.csv.gz'):
                out[key]=pd.read_csv(io.BytesIO(raw),compression='gzip',float_precision='round_trip',dtype=float)
            else: raise KeyError(key)
    return out

def xlsx_name(g):
    return f'{g}mm/BRH_{g}mm.xlsx' if g else 'BRH_20-80mm.xlsx'

class Workbook:
    def __init__(self,out,g,status):
        self.g=g
        self.name=xlsx_name(g)
        self.file=out/self.name
        self.file.parent.mkdir(exist_ok=True,parents=True)
        self.rows=[]
        self.status=status
        self.title=f'{g} mm' if g else '20–80 mm  ·  간극 비교와 빔 분석'
        self.w=xlsxwriter.Workbook(str(self.file),dict(constant_memory=True,strings_to_formulas=False,strings_to_urls=False))
        self.w.set_properties(dict(title='eduPIC BRH  |  '+self.title,author='eduPIC',subject='Origin 그래프 데이터 · 13.56 MHz',created=datetime.datetime(2026,12,21)))
        self.first=self.w.add_worksheet('Index')
        self.cache={}
    def style(self,**args):
        token=tuple(sorted(args.items()))
        if token not in self.cache:
            self.cache[token]=self.w.add_format(dict(font_name='Calibri',font_size=11,font_color=INK,valign='vcenter')|args)
        return self.cache[token]
    def head(self,color=TEAL):
        return self.style(bold=1,bg_color=color,font_color='white',text_wrap=1,align='center')
    def body(self,kind='y',fmt=None):
        return self.style(num_format=fmt or 'General',bg_color={'x':'#E2F3F0','y':'#FFFFFF','err':'#FFF1E3','id':'#EEF3F7','z':'#FFFFFF'}[kind],
            font_color={'err':GOLD,'x':TEAL}.get(kind,INK),align='right' if fmt else 'left',indent=1 if not fmt else 0)
    def start(self,key,color):
        s=self.w.add_worksheet(key)
        s.set_tab_color(color)
        s.freeze_panes(1,1)
        s.hide_gridlines(2)
        s.set_zoom(85)
        s.set_default_row(16)
        s.set_row(0,33)
        s.set_landscape()
        s.repeat_rows(0)
        s.set_footer('&LBRH   /   13.56 MHz   /   '+self.title+'&R&P / &N')
        return s
    def register(self,key,fig,title,kind,source,nrow,ncol,unit,note,sel=None):
        if isinstance(fig,str):fig=[fig]
        assert nrow>0 and ncol>0 and ncol<16384 and nrow<1048576
        span=sel or ('B2:' if kind=='Z' else 'A2:')+xl_col_to_name(ncol-1)+str(nrow+1)
        import re
        ref=re.sub(r'([A-Z]+)([0-9]+)',r'$\1$\2',span)
        self.w.define_name('Origin_'+key,"='"+key+"'!"+ref)
        self.rows.append(dict(file=self.name,sheet=key,figures=fig,title=title,kind=kind,range=span,nrows=nrow,ncols=ncol,unit=unit,note=note,source=source))
    def xy(self,key,fig,title,cols,source,note='',unit='',sel=None):
        """Columns use (heading, values [, role, format]). No decorative rows in the numeric area."""
        s=self.start(key,TEAL)
        lengths=[];values=[];formats=[]
        for i,col in enumerate(cols):
            label,arr=col[:2]
            role=col[2] if len(col)>2 else ('x' if i==0 else 'y')
            a=np.asarray(arr)
            lengths.append(len(a))
            assert a.ndim==1
            fmt=col[3] if len(col)>3 else ('0' if a.dtype.kind in 'iub' else SCI if a.dtype.kind=='f' else None)
            if fmt and a.dtype.kind=='f':
                assert not np.isinf(a).any(),(key,label)
                vals=[None if not math.isfinite(x) else x for x in a.tolist()]
            elif a.dtype.kind=='b':vals=a.astype(int).tolist()
            else:vals=a.tolist()
            width=max(15,min(39,max(map(len,label.split('\n')))+5),26 if fmt==SCI else 20)
            if not fmt:width=max(width,min(43,max(len(str(x)) for x in vals)+4))
            s.set_column(i,i,width)
            s.write_string(0,i,label,self.head(dict(x=TEAL,y=NAVY,err=GOLD,id=PLUM)[role]))
            values.append(vals);formats.append(self.body(role,fmt))
        assert len(set(lengths))==1,(key,lengths)
        for i,row in enumerate(zip(*values),1):
            for j,t in enumerate(row):
                if t is None or (type(t)==float and math.isnan(t)):continue
                if isinstance(t,str):s.write_string(i,j,t,formats[j])
                else:s.write_number(i,j,t,formats[j])
        self.register(key,fig,title,'XY',source,lengths[0],len(cols),unit,note,sel)
    def matrix(self,key,fig,title,x,y,z,axis,unit,source,note='',count=False):
        """B2 onward is only Z. Top row holds X coordinates. First column holds Y."""
        s=self.start(key,PLUM)
        x,y,z=map(np.asarray,(x,y,z))
        assert z.shape==(len(y),len(x)) and not np.isinf(z).any(),key
        s.set_column(0,0,24)
        s.set_column(1,len(x),15 if count else 26)
        s.write_string(0,0,axis,self.head(NAVY))
        xfmt=self.style(bold=1,bg_color=PLUM,font_color='white',num_format='0.##############',align='center')
        yfmt=self.body('x','0.##############')
        f=self.body('z','0' if count else SCI)
        for j,t in enumerate(x,1):s.write_number(0,j,float(t),xfmt)
        for i,(u,row) in enumerate(zip(y,z),1):
            if isinstance(u,str):s.write_string(i,0,u,self.body('x'))
            else:s.write_number(i,0,float(u),yfmt)
            for j,t in enumerate(row.tolist(),1):
                if math.isfinite(t):s.write_number(i,j,t,f)
        self.register(key,fig,title,'Z',source,len(y),len(x)+1,unit,note)
    def close(self):
        s=self.first
        s.set_tab_color(NAVY);s.hide_gridlines(2);s.set_zoom(85)
        for i,width in enumerate([6,25,35,21,21,57,32]):s.set_column(i,i,width)
        def banner(r,t,fg,bg,sz,ht,bold=False):
            s.set_row(r,ht);s.merge_range(r,0,r,6,t,self.style(font_size=sz,bold=bold,font_color=fg,bg_color=bg,indent=1,text_wrap=True))
        banner(0,'BRH    /    '+self.title,'white',NAVY,19,40,True)
        banner(1,'Ar    ·    20 mTorr    /    350 K    /    13.56 MHz    /    상부 250 V peak    /    하부 접지    /    eduPIC     '+RUN,'white',TEAL,11,25,True)
        banner(2,self.status,GOLD,'#FFF1DF',11,32,True)
        banner(3,'Origin으로 복사    |    아래 범위를 클릭해 선택한 뒤 Ctrl+C → Origin에서 첫 셀에 Ctrl+V. 첫 행은 열 이름과 단위이고 숫자는 2행부터입니다. 빈칸은 결측값입니다.',NAVY,'#EFF6F7',11,28)
        banner(4,'XY    |    청록색 열은 X, 남색 열은 Y, 주황색 열은 오차 폭입니다.    •    Z    |    첫 행에 X, 첫 열에 Y가 있습니다. B2부터의 값만 복사하거나 축과 함께 Virtual Matrix로 사용하세요.',NAVY,'#EFF6F7',11,29)
        for i,t in enumerate(['','시트 열기','그림 · 패널','복사 범위','단위','읽는 방법','원자료']):
            s.write_string(5,i,t,self.head())
        s.set_row(5,25);s.freeze_panes(6,2)
        for i,e in enumerate(self.rows,6):
            name=e['sheet'];rng=e['range'];bg='#F1F6F9' if i%2 else '#FFFFFF'
            s.set_row(i,46)
            base=dict(bg_color=bg,text_wrap=True,indent=1)
            for c,text in [(2,e['title']),(4,e['unit']),(5,e['note']),(6,e['source'])]:
                s.write_string(i,c,text,self.style(**base,font_size=10 if c>=5 else 11))
            s.write_string(i,0,e['kind'],self.head(PLUM if e['kind']=='Z' else TEAL))
            for c,place,label in [(1,'A1',name),(3,rng,rng)]:
                s.write_url(i,c,"internal:'"+name+"'!"+place,self.style(**base,bold=1,font_color=TEAL,underline=1),label)
        n=len(self.rows)+6
        s.autofilter(5,0,n-1,6)
        s.write_url(n+1,1,BASE+(f'{self.g}mm/' if self.g else '')+'README.md',self.style(font_color=TEAL,underline=1,bold=1),'GitHub 보고서 열기')
        s.set_landscape();s.fit_to_pages(1,0);s.repeat_rows(0,5)
        self.w.close()
        print(self.name,len(self.rows),'data sheets',self.file.stat().st_size,'bytes',flush=True)
        return self.rows

def curve(x,y):return (x,y,'x',SHORT)
def small(x,y):return (x,y,'y',SHORT)
def counts(x,y):return (x,y,'y','0')
def error(x,y):return (x,y,'err',SCI)
def status(x,y):return (x,y,'id','0')
def label(x,y):return (x,y,'id',None)
def get_histogram(d):
    return payload(d,['histogram_counts.npz'])['histogram_counts.npz']
def spectral(hist):
    edges=hist['energy_edges_eV']
    width=np.diff(edges);centers=(edges[1:]+edges[:-1])/2
    E=hist['E_counts'];Ex=hist['Ex_counts']
    assert E.shape==Ex.shape==(20,200,2,271) and len(centers)==270 and edges[-1]==500
    def norm(n):return n/np.maximum(n.sum(axis=-1,keepdims=True),1)/width
    return edges,centers,E,Ex,norm
def central(hist):
    edges,y,E,X,norm=spectral(hist)
    n=E[9:11].sum(axis=(0,1,2))[:-1];m=X[9:11].sum(axis=(0,1,2))[:-1]
    return y,norm(n)/np.sqrt(y),norm(m)
def history(d):
    a=table(d/'history.csv')
    assert np.array_equal(a.RF,np.arange(1,len(a)+1))
    return a.RF.to_numpy(),a.e_macroparticles.to_numpy(),a.i_macroparticles.to_numpy()
def native_gap(b,d,g,fig):
    with packed(d) as z:
        note=read(d/'core_manifest.json')['measurement_note']
        den=load(z,'density');ep=load(z,'eepf');ion=load(z,'ifed')
        bal=table(z.open('particle_balance.csv'))
        assert len(bal)==(1 if g==25 else 1000)
        a=int(bal.RF_cycle.iloc[0]);h=int(bal.RF_cycle.iloc[-1])
        assert np.array_equal(bal.RF_cycle,np.arange(a,h+1))
        assert a==h==200 if g==25 else (a==read(d/'measurement_summary.json')['first_RF'] and h==read(d/'measurement_summary.json')['last_RF'])
        tag='소멸 전 과도구간 RF 200' if g==25 else f'RF {a}–{h}'
        dist=tag if g==25 else f'마지막 20 RF ({h-19}–{h})'
        if g!=25:assert str(h-19) in z.read('distribution_note.txt').decode()
        b.xy('Density',fig('density'),'전자·이온 밀도 분포',[curve('x (mm)',1000*den[:,0]),('n_e (m⁻³)',den[:,1]),('n_i (m⁻³)',den[:,2])],
             'density.dat',tag+' · x = 0 하부 접지, x = L 상부 RF.','m⁻³')
        b.xy('EEPF',fig('distributions'),'중앙 10% EEPF',[curve('E (eV)',ep[:,0]),('EEPF (eV⁻¹·⁵)',logview(ep[:,1])),('EEPF raw (eV⁻¹·⁵)',ep[:,1])],
             'eepf.dat',dist+' · 그림은 0–60 eV. B열에서 로그축의 0은 비우고 C열에 원값을 남겼습니다.','eV⁻³ᐟ²',f'A2:B{len(ep)+1}')
        b.xy('IonEnergy',fig('distributions'),'전극별 이온 에너지 분포',[curve('Ion E (eV)',ion[:,0]),('Upper RF (eV⁻¹)',ion[:,1]),('Lower GND (eV⁻¹)',ion[:,2])],
             'ifed.dat',dist+' · 두 전극의 PDF.','eV⁻¹')
        keys=['e_loss_lower','e_loss_upper','i_loss_lower','i_loss_upper']
        flux=[sum(bal[k].tolist())*WEIGHT/(AREA*(len(bal)/FREQ)) for k in keys]
        b.xy('WallFlux',fig('walls'),'전극별 입자 손실',[('Particle / wall',['e lower','e upper','ion lower','ion upper']),('Flux (m⁻² s⁻¹)',flux)],
            'particle_balance.csv',tag+' · 입자종과 전극을 묶은 범주형 X축입니다.','m⁻² s⁻¹')
        keys=['e_field_work_J','i_field_work_J','e_wall_energy_J','i_wall_energy_J']
        power=[sum(bal[k].tolist())/(AREA*(len(bal)/FREQ)) for k in keys]
        b.xy('Power',fig('power'),'전기장 일과 벽 에너지 손실',[('Channel',['e field work','ion field work','e wall loss','ion wall loss']),('Power / area (W/m²)',power)],
             'particle_balance.csv',tag+' · 전극 단위 면적당 전력입니다.','W/m²')
        for key,panel,title,var,unit in [('Heat_e','heating','전자 가열 〈jₑ〉〈E〉','powere','W/m³'),('Heat_i','heating','이온 가열 〈jᵢ〉〈E〉','poweri','W/m³'),
               ('Potential','fields','전위','pot','V'),('E_Field','fields','전기장','efield','V/m'),
               ('MeanEnergy','ionization','평균 전자 에너지','meanee','eV'),('Ionization','ionization','전자 충돌 이온화율','ioniz','m⁻³ s⁻¹')]:
            m=load(z,var+'_xt')
            assert m.shape==(len(den),200) and np.isfinite(m).all()
            b.matrix(key,fig(panel),title,(np.arange(m.shape[1])+.5)/m.shape[1],np.linspace(0,g,len(m)),m,
                     'x (mm) ↓   /   t/T →',unit,var+'_xt.dat',tag+' · 행은 물리 격자, 열은 RF 위상 중심입니다. 색상 범위로 값을 자르지 않았습니다.')
        nx=len(den)
        b.xy('Grid', [fig(v) for v in ('heating','fields','ionization')], '공간 좌표 대응표',
          [('Row index (0-based)',np.arange(nx)),small('Grid node (mm)',np.linspace(0,g,nx)),small('Image center (mm)',(np.arange(nx)+.5)*g/nx)],
          'density.dat / imshow','행렬의 A열은 실제 위치입니다. 그림처럼 x = 0–L 전체에 픽셀을 배치할 때는 C열을 사용합니다.','mm')


def paths(b,d,g,fig,t):
    # Use the solver's first measurement time, including restored measurement epochs.
    s=read(d/'status.json')
    t0=float(s['measurement_start_time_s'])
    uid=t.uid.to_numpy();ids,numbers=np.unique(uid,return_counts=True)
    chosen=ids[np.argsort(numbers)[-12:]]
    samples=[]
    for u in chosen:
        q=t.loc[t.uid.eq(u)].sort_values('t_s')
        if len(q)<2:continue
        times=(q.t_s.to_numpy()-t0)*FREQ
        samples.append((int(u),times,q.x_m.to_numpy()*1000,q.E_staggered_eV.to_numpy(),
                        q.W_cumulative_eV.to_numpy()-q.W_cumulative_eV.iloc[0]))
    assert len(samples)>0
    n=max(len(a[1]) for a in samples)
    assert min(q[1].min() for q in samples)>-1e-5 and max(q[1].max() for q in samples)<5.001
    def pad(x): return np.pad(x,(0,n-len(x)),constant_values=np.nan)
    for sheet,idx,title,unit in [('Path_x',2,'표본 전자의 위치','mm'),('Path_K',3,'궤적 색상에 사용한 운동에너지','eV'),('Path_W',4,'첫 표본 이후 누적 전기장 일','eV')]:
        cols=[]
        for u,*_ in samples:
            a=next(r for r in samples if r[0]==u)
            cols.extend([curve(f't/T · UID {u}',pad(a[1])),(f'{sheet[-1]} ({unit}) · UID {u}',pad(a[idx]))])
        note='첫 측정 블록의 처음 5 RF. 인접한 두 열이 한 전자의 X, Y입니다.'
        if sheet=='Path_K':note+=' 선분 색상은 시작점의 에너지를 씁니다.'
        b.xy(sheet,fig('trajectories'),title,cols,'brh_trajectories.csv.gz',note,unit)

def diagnostics(b,d,g,fig):
    s=read(d/'measurement_summary.json')
    p=payload(d,['upper_returns.npy','brh_trajectories.csv.gz','histogram_counts.npz','work_sum_eV.npy'])
    a=p['upper_returns.npy']
    assert len(a)==s['powered_side_returns'] and (a['side']==1).all()
    tau=a['tau_RF'];work=a['W_field_eV'];coll=a['dK_collision_parent_eV']
    ret=fig('brh_returns');pers=fig('phase_persistence')
    src='upper_returns.npy'
    bins=np.linspace(0,6,121);values=np.histogram(tau,bins=bins)[0]
    b.xy('FlightHist',ret,'왕복 시간 분포',[curve('τ/T center',(bins[:-1]+bins[1:])/2),counts('Events',values),small('Lower (T)',bins[:-1]),small('Upper (T)',bins[1:])],
         src,'0–6 RF를 0.05 RF 간격으로 집계했습니다. B열은 로그축에 표시한 빈도입니다.','건','A2:B121')
    for key,srcfig,title,f1,f2 in [('PhasePair',ret,'출발 위상과 재도착 위상','start_phase','end_phase'),('TurnPair',pers,'이전 반사 위상과 다음 반사 위상','turn_start_phase','turn_end_phase')]:
        z,x,y=np.histogram2d(a[f1],a[f2],bins=40)
        assert z.sum()==len(a)
        b.matrix(key,srcfig,title,(x[1:]+x[:-1])/2,(y[1:]+y[:-1])/2,z.T,'Y ↓  /  X →  (t/T)','건',src,'X = '+f1+', Y = '+f2+'. 40 × 40 구간의 중심 좌표와 실제 빈도입니다.',True)
    x=np.linspace(0,4,41);y=[];n=[]
    for lo,hi in zip(x[:-1],x[1:]):
        q=work[(tau>=lo)&(tau<hi)]
        y.append(q.mean() if len(q)>=5 else np.nan);n.append(len(q))
    b.xy('FlightWork',ret,'왕복 시간별 평균 전기장 일',[curve('τ/T center',(x[:-1]+x[1:])/2),('Mean W (eV)',y),counts('Events',n),small('Lower (T)',x[:-1]),small('Upper (T)',x[1:])],
         src,'구간 [하한, 상한) 내 표본이 5개 미만이면 평균을 비웁니다. 충돌한 왕복도 포함합니다.','eV/왕복','A2:B41')
    candidate=(a['near_fundamental']>0)&(a['consecutive_returns']>=2)
    assert candidate.sum()==s['candidate_returns']
    masks=[np.ones(len(a),dtype=bool),candidate,(a['n_elastic']+a['n_excitation']+a['n_ionization'])==0,(a['n_excitation']+a['n_ionization'])>0]
    av=lambda v:[v[q].mean() if q.any() else np.nan for q in masks]
    b.xy('GroupWork',ret,'왕복 집단별 에너지 변화',[('Population',['all','phase candidate','no MCC','inelastic']),('Field work (eV)',av(work)),('Parent MCC (eV)',av(coll)),counts('Events',[q.sum() for q in masks])],
         src,'1T 후보는 충돌을 포함합니다. 전기장 일과 충돌에 따른 원 전자의 에너지 변화를 나눴습니다.','eV/왕복','A2:C5')
    m=min(10,max(2,int(a['consecutive_returns'].max())))
    cnt=np.histogram(a['consecutive_returns'],bins=np.arange(-.5,m+1.5))[0]
    b.xy('Streak',pers,'연속 1T 근접 왕복 횟수',[('Consecutive returns',np.arange(m+1)),counts('Events',cnt)],src,'각 왕복의 1T 허용폭은 ±0.1 RF입니다. 로그축의 원빈도입니다.','건')
    paths(b,d,g,fig,p['brh_trajectories.csv.gz'])
    hist=p['histogram_counts.npz'];edges,y,E,X,norm=spectral(hist)
    sel=[0,2,5,9,14,17,19]
    idx=[f'x/L = {(k+.5)/20:.3f}' for k in sel]
    assert int(E.sum())==s['hist_total_samples']
    for key,count,title,unit,lim in [('EEPF_x',E,'위치별 총에너지 EEPF','eV⁻³ᐟ²',60),('Axial_x',X,'위치별 축방향 에너지 PDF','eV⁻¹',40)]:
        arr=norm(count.sum(axis=(1,2))[:,:-1])
        if key=='EEPF_x':
            arr=arr/np.sqrt(y)
            ref=table(d/'data/position_eepf.csv')
            assert np.allclose(arr.ravel(),ref['EEPF_eV-1.5'],rtol=1.e-10,atol=1.e-15)
        b.xy(key,fig('eepf_positions'),title,[curve('Energy (eV)',y)]+[(name,arr[i]) for name,i in zip(idx,sel)],
            'histogram_counts.npz',f'각 위치에서 500 eV 미만 표본으로 정규화했습니다. 그래프는 0–{lim} eV를 표시하며 로그축의 0도 저장합니다.',unit)
    phase=(np.arange(200)+.5)/200
    phase_pdf=norm(E[9:11].sum(axis=(0,2))[:,:-1]).T
    b.matrix('EEDF_log',fig('phase_eedf'),'위상별 EEDF · 그림의 로그값',phase,y,np.log10(np.maximum(phase_pdf,1.e-8)),
             'E (eV) ↓   /   t/T →','log₁₀ EEDF','histogram_counts.npz','중앙 10% · 최솟값 10⁻⁸ 적용 후 로그 변환. 그림 축 0–40 eV, 색상 범위 −6~1.')
    b.matrix('EEDF_linear',fig('phase_eedf'),'위상별 EEDF · 선형 원값',phase,y,phase_pdf,
             'E (eV) ↓   /   t/T →','eV⁻¹','histogram_counts.npz','각 위상에서 에너지 구간 폭으로 나눈 PDF입니다. 에너지 간격은 균일하지 않습니다.')
    b.xy('EnergyBins',[fig('phase_eedf'),fig('eepf_positions')],'에너지 구간 경계',[curve('Center (eV)',y),small('Lower (eV)',edges[:-1]),small('Upper (eV)',edges[1:]),small('Width (eV)',np.diff(edges))],
         'histogram_counts.npz','PDF는 각 구간의 폭을 반영합니다. 500 eV 이상 오버플로 표본은 제외했습니다.','eV')
    power=scaled_work(p['work_sum_eV.npy'],g,s['duration_s'])
    assert np.isclose(power.mean(axis=1)@np.r_[.5,np.ones(len(power)-2),.5]*g*.001/(len(power)-1),s['all_fieldwork_eV']*WEIGHT*E_CHARGE/(AREA*s['duration_s']),rtol=1.e-7,atol=1.e-8)
    b.matrix('KickWork',fig('instantaneous_work'),'순간 전기장 일의 평균',phase,np.linspace(0,g,len(power)),power,'x (mm) ↓   /   t/T →','W/m³','work_sum_eV.npy','전자 속도 갱신 단계의 일을 셀 부피와 위상 구간 시간으로 나눈 값입니다. 경계 격자는 절반 부피를 사용합니다.')

def gap_book(src,out,g):
    d=src/f'{g}mm';s=read(d/'status.json')
    rf,e,i=history(d)
    assert len(rf)==s['checkpoint_cycle'] and s['measured_RF']==(0 if g<30 else 1000)
    assert (s['status']=='extinguished' and e[-1]==0) if g<30 else s['status']=='measurement_limit_reached'
    if g<30:
        status_line=f'전자 소멸    /    RF {len(rf):,} 종료    /    정상 측정 없음    /    '+('입자 수 이력과 환산 밀도만 제공합니다.' if g==20 else '공간 분포와 전력 등은 소멸 전 RF 200 단일 주기의 과도 상태입니다.')
    else:
        a=read(d/'measurement_summary.json')
        status_line=f'측정 RF {a["first_RF"]:,}–{a["last_RF"]:,}    /    측정 1,000 RF 상한에서 종료    /    전체 수렴 기준 미충족    /    중앙 EEPF와 이온 분포는 마지막 20 RF만 사용합니다.'
        if g in (75,80):status_line+=' 복원한 누적값 포함.'
    b=Workbook(out,g,status_line)
    fig=lambda v:f'{g}mm/figures/{v}.png'
    b.xy('Particles',fig('convergence'),'입자 수 이력',[('RF cycle',rf),counts('Electrons',e),counts('Ions',i)],'history.csv','초기 과도구간부터 마지막 저장 주기까지의 모의 입자 수입니다.','개')
    vol=AREA*g/1000
    b.xy('MeanDensity',fig('convergence'),'체적 평균 밀도 이력',[('RF cycle',rf),('n_e (m⁻³)',e*WEIGHT/vol),('n_i (m⁻³)',i*WEIGHT/vol)],'history.csv','모의 입자 수 × 112,000 ÷ 방전 체적. 전극 면적은 10⁻⁴ m²입니다.','m⁻³')
    if g>=25:native_gap(b,d,g,fig)
    if g>=30:diagnostics(b,d,g,fig)
    return b.close()


def comparison(b,src):
    d=src/'comparison/data'
    p=table(d/'gap_parameters.csv')
    cf=table(src/'collisionfree_review/collisionfree_gap_summary.csv').query('measured_RF > 0').copy()
    original=table(src/'brh_gap_summary.csv')
    timeline=table(d/'gap_status.csv')
    assert list(timeline.gap_mm)==GAPS and list(p.gap_mm)==list(cf.gap_mm)==list(original.gap_mm)==MEASURED
    assert np.all(p.measured_RF==1000) and not any(p.all_criteria_passed)
    assert np.allclose(p.candidate_event_fraction,original.candidate_event_fraction,equal_nan=True)
    assert np.allclose(p.electron_field_power_Wm2,cf.electron_net_field_power_Wm2)
    fig=lambda name:'comparison/figures/'+name+'.png'
    x=('Gap (mm)',p.gap_mm)
    gp='gap_parameters.csv'
    cfig='collisionfree_review/collisionfree_gap_review.png'
    b.xy('FreeRuns',cfig,'무충돌 1 RF 연속 왕복',
         [x,counts('Runs / 1,000 RF',cf.collisionfree_observed_runs_per_1000RF),counts('Second+ returns',cf.collisionfree_second_plus_returns),
          counts('Distinct UIDs',cf.strict_distinct_UIDs),counts('Free 1T returns',cf.collisionfree_near_1T_returns)],
         'collisionfree_gap_summary.csv','첫 패널은 전체 전자 중 비율이 아닌, 같은 UID가 무충돌로 2회 이상 연속 왕복한 구간 수입니다.','구간/1,000 RF','A2:B12')
    power_err=cf[['power_20RF_variation_Wm2','power_40RF_variation_Wm2']].max(axis=1)
    work_err=cf[['strict_work_20RF_variation_eV','strict_work_40RF_variation_eV']].max(axis=1)
    b.xy('FreeWork',cfig,'전체 전자 전력과 무충돌 반복 왕복의 일',
         [x,('Net power (W/m²)',cf.electron_net_field_power_Wm2),error('± Power (W/m²)',power_err),
          ('Second+ W (eV)',cf.strict_mean_signed_work_eV),error('± W (eV)',work_err),counts('N second+',cf.collisionfree_second_plus_returns)],
         'collisionfree_gap_summary.csv','B–C는 전체, D–E는 두 번째 이후 왕복입니다. 오차 폭은 20·40 RF 블록 중 큰 2.3 SE 변동 지표입니다.','W/m², eV')
    b.xy('RF_windows',cfig,'간극별 측정 구간과 종료 사유',
         [('Gap (mm)',timeline.gap_mm),counts('RF end',timeline.checkpoint_RF),counts('RF measured',timeline.measured_RF),
          counts('RF first',timeline.RF_first),counts('RF last',timeline.RF_last),label('Status',timeline.status),
          status('Background (1=pass)',[None if i<30 else int(v) for i,v in zip(timeline.gap_mm,timeline.background_passed)]),
          status('Full (1=pass)',[None if i<30 else int(v) for i,v in zip(timeline.gap_mm,timeline.all_criteria_passed)])],
         'gap_status.csv','20·25 mm 전자 소멸. 나머지 간극은 모두 측정 상한 종료입니다. 75·80 mm는 복원 누적값을 포함합니다.','RF')
    panels=[('Plasma','밀도와 에너지 환산 온도',[('n_e volume (m⁻³)',p.ne_volume_m3),('n_e center (m⁻³)',p.ne_central10_m3),
           ('Te volume (eV)',p.Te_energy_equiv_eV),('Te center (eV)',p.Te_central10_energy_equiv_eV)],'m⁻³, eV'),
        ('ExitEnergy','쉬스 이탈 에너지와 고에너지 분율',[('Upper mean (eV)',p.upper_Eout_mean_eV),('Upper P90 (eV)',p.upper_Eout_p90_eV),
           ('Lower mean (eV)',p.lower_Eout_mean_eV),('Center E ≥ 20 eV (0–1)',p.central_fraction_E_ge20eV)],'eV, 분율 0–1'),
        ('PowerIon','전체 전자 흡수 전력과 이온화율',[('Power (W/m²)',p.electron_field_power_Wm2),('Ionization (m⁻³ s⁻¹)',p.mean_ionization_m3s)],'W/m², m⁻³ s⁻¹')]
    for key,title,cols,unit in panels:
        b.xy(key,fig('gap_parameters'),title,[x]+cols+[status('Background (1=pass)',p.background_passed)],gp,
          '중앙은 간극의 중앙 10%입니다. 마지막 열 1은 채운 점, 0은 빈 점입니다.',unit,'A2:'+xl_col_to_name(len(cols))+'12')
    f=100*p.candidate_event_fraction;ef=100*p.candidate_fraction_uncertainty
    b.xy('Candidate', ['figures/brh_gap_compare.png',fig('gap_brh')],'충돌 포함 1T 후보 분율',
        [x,('Candidates (%)',f),error('Symmetric ± (%p)',ef),error('Lower − (%p)',np.minimum(f,ef)),error('Upper + (%p)',ef),
         status('Background (1=pass)',p.background_passed)],
        'brh_gap_summary.csv / '+gp,'전체 결과의 대칭 오차는 C열, 비교 페이지의 하한을 0으로 제한한 양방향 오차는 D·E열입니다.','%, %p')
    b.xy('CandidateWork',['figures/brh_gap_compare.png',fig('gap_brh')],'1T 후보 전기장 일과 순변화',
         [x,('Candidate W (eV)',p.candidate_fieldwork_eV),error('± W (eV)',p.candidate_work_uncertainty_eV),
          ('All returns W (eV)',p.all_returns_fieldwork_eV),('Candidate ΔK (eV)',p.candidate_net_dK_eV)],
         gp,'전체 결과의 검은 ×는 D열입니다. 비교 페이지의 녹색 사각형은 E열입니다. 후보가 없으면 평균은 비웁니다.','eV/왕복')
    b.xy('CandidateUID',fig('gap_brh'),'후보 UID 분율과 최장 1T 연속 왕복',
         [x,('Candidate UIDs (%)',100*p.candidate_UID_fraction),counts('Longest run',p.max_observed_near_run),
          counts('Return UIDs',p.detected_return_UIDs),counts('Candidate UIDs',p.candidate_UIDs)],gp,'하단 두 패널. 한 번 이상 왕복한 UID가 분모입니다.','%, 회','A2:C12')
    # Align variable-length traces by their true RF or k. Missing observations remain empty.
    H={g:history(src/f'{g}mm') for g in GAPS}
    n=max(len(z[0]) for z in H.values());cycles=np.arange(1,n+1)
    for sheet,title,unit in [('RF_density','간극별 전자 밀도 이력','m⁻³'),('RF_ratio','첫 RF 대비 전자 수','비율')]:
        cols=[('RF cycle',cycles)]
        for g,(rf,e,_) in H.items():
            y=e*WEIGHT/(AREA*g/1000) if sheet=='RF_density' else e/max(1,e[0])
            cols.append((f'{g} mm',np.pad(y,(0,n-len(y)),constant_values=np.nan)))
        b.xy(sheet,['figures/progress.png',fig('overview_progress')],title,cols,'각 간극의 history.csv','초기 과도구간부터 표시합니다. 해당 간극의 계산 종료 뒤는 공란입니다.',unit)
    hh=[central(get_histogram(src/f'{g}mm')) for g in MEASURED]
    for i,key,title,unit in [(1,'CenterEEPF','간극별 중앙 10% EEPF','eV⁻³ᐟ²'),(2,'CenterEx','간극별 중앙 10% 축방향 에너지 PDF','eV⁻¹')]:
        cols=[curve('E (eV)' if i==1 else 'Ex (eV)',hh[0][0])]
        for g,z in zip(MEASURED,hh):
            assert np.array_equal(z[0],hh[0][0])
            cols.append((f'{g} mm',z[i]))
        b.xy(key,'figures/eepf_gap_compare.png',title,cols,'histogram_counts.npz','1,000 RF 원시 빈도를 합친 뒤 에너지 폭으로 정규화했습니다. 로그축에 표시되지 않는 0도 보존합니다.',unit)
    groups=defaultdict(dict)
    for g in MEASURED:
        u=table(d/f'{g}mm_uid_counts.csv.gz')
        for k in ('candidate_returns','observed_candidate_episodes'):
            groups[k][g]=u[k].value_counts().sort_index()/len(u)*100
        q=table(d/f'{g}mm_episode_energy.csv.gz')
        if len(q):
            a=q.groupby('return_index')
            for k in ['delta_K_eV','field_work_eV','collision_dK_eV']:
                groups[k][g]=a[k].mean()
            groups['sizes'][g]=a.size()
    for var,key,title,unit in [
        ('candidate_returns','UID_counts','UID당 후보 왕복 횟수 분포','%'),
        ('observed_candidate_episodes','UID_episodes','UID당 연속 후보 구간 수 분포','%'),
        ('delta_K_eV','Episode_dK','순번별 누적 운동에너지 변화','eV'),
        ('field_work_eV','Episode_W','순번별 누적 전기장 일','eV'),
        ('collision_dK_eV','Episode_C','순번별 누적 충돌 에너지 변화','eV'),
        ('sizes','Episode_N','순번별 관측 구간 수','구간')]:
        uid=key.startswith('UID')
        data=pd.DataFrame(groups[var]).sort_index()
        b.xy(key,fig('uid_counts' if uid else 'episode_energy'),title,
            [('Count per UID' if uid else 'Return k',data.index)]+[(f'{g} mm',data[g],'y','0' if key=='Episode_N' else SCI) for g in data],
            '*_uid_counts.csv.gz' if uid else '*_episode_energy.csv.gz',
            '후보가 없는 UID도 분모에 포함합니다. 그림에서 생략한 빈도 0 구간은 공란입니다.' if uid else '순번 k까지 관측한 구간을 집계했습니다. k에 따라 표본 수가 달라집니다.',unit)
    for g in MEASURED:
        srcfile=d/f'{g}mm_selected_trace.csv'
        if not srcfile.exists():
            assert not (src/fig(f'energy_trace_{g}mm')).exists()
            continue
        q=table(srcfile);enc=table(d/f'{g}mm_selected_encounters.csv').query('side==0')
        size=max(len(q),len(enc))
        y=q.reindex(range(size))
        low=enc.reset_index(drop=True).reindex(range(size))
        b.xy(f'Trace_{g}mm',fig(f'energy_trace_{g}mm'),f'{g} mm · UID {int(q.uid.iloc[0])} 에너지 추적',
            [curve('Upper t/T',y.time_RF),('Upper K (eV)',y.K_eV),('Σ W (eV)',y.cumulative_field_work_eV),
             ('Σ ΔK collision (eV)',y.cumulative_collision_dK_eV),('ΔK (eV)',y.delta_K_eV),
             ('Σ W sheath (eV)',y.cumulative_detected_sheath_work_eV),('τ/T',y.tau_RF),
             ('Candidate τ/T',y.tau_RF.where(y.candidate.eq(1))),curve('Lower t/T',low.time_RF),('Lower K (eV)',low.exit_K_staggered_eV)],
             'selected_trace / encounters','A–H는 상부, I–J는 하부의 독립적인 시간축입니다. H열은 후보 왕복에 표시한 빨간 점입니다.','eV, RF')

def beam(b,src):
    d=src/'beam_review/data'
    data=lambda name:table(d/(name+'.csv'))
    fig=lambda name:'beam_review/figures/'+name+'.png'
    z=data('gap')
    assert list(z.gap_mm)==MEASURED and z.loc[z.gap_mm.eq(50),'repeated_free_runs'].item()==63
    b.xy('Beam_gap',fig('gap'),'간극별 반복 구간과 가열',
         [('Gap (mm)',z.gap_mm),counts('Runs / 1,000 RF',z.repeated_free_runs),('Net power (W/m²)',z.net_P_Wm2),
          ('Electron column (10¹³ m⁻²)',z.ne_column_m2/1.e13),('Work (eV/electron/RF)',z.eV_electron_RF)],
         'beam_review/data/gap.csv','위 왼쪽부터 오른쪽으로 네 패널의 값입니다. D열은 그림처럼 10¹³으로 나눈 값입니다.','구간, W/m², 10¹³ m⁻², eV')
    edge=data('sheath_proxy').query('gap_mm==50 and ratio==0.8')
    e=data('reflection_work').query('gap_mm==50 and selection=="strict_second_plus"')
    assert len(e)==64
    b.xy('Sheath_50',fig('phase'),'50 mm · 상부 쉬스 경계',
         [curve('Phase t/T',edge.phase),('Sheath (mm)',edge.width_mm)],'sheath_proxy.csv','nₑ/nᵢ = 0.8 경계입니다. 그림의 위상 범위는 0.20–0.78입니다.','mm')
    b.xy('Reflection_50',fig('phase'),'50 mm · 무충돌 반복 왕복의 일',
         [curve('Turn phase t/T',e.turn_end_phase),('W (eV)',e.Wtotal_eV),('W positive (eV)',e.Wtotal_eV.where(e.Wtotal_eV>0)),
          ('W nonpositive (eV)',e.Wtotal_eV.where(e.Wtotal_eV<=0)),status('UID',e.uid)],
         'reflection_work.csv','두 번째 이후 64회. B열은 전체, C·D열은 원 그림의 주황·청록색 계열입니다.','eV','A2:B65')
    values=[];n=[]
    for lo,hi in [(.375,.5),(.5,.625)]:
        p=e.loc[e.turn_end_phase.between(lo,hi,inclusive='left'),'Wtotal_eV']
        values.append(p.mean());n.append(len(p))
    b.xy('PhaseMeans',fig('phase'),'50 mm · 반사 위상대의 평균선',
         [curve('Start t/T',[.375,.50]),('Mean W (eV)',values),small('End t/T',[.50,.625]),counts('N',n)],
         'reflection_work.csv','각 [시작, 끝) 구간에서 그린 평균 수평선과 표본 수입니다.','eV')
    u=data('first_exit').query('gap_mm==50 and axis=="K0" and 1<=k<=5 and low_eV<24').sort_values(['low_eV','k'])
    assert len(u)==35 and np.allclose(u.reached/u.N0,u.fraction,rtol=1e-9)
    bands=['0–2','2–4','4–6','6–8','8–12','12–16','16–24']
    for name,title,var,unit,factor in [('Reach_50','초기 에너지별 도달률','fraction','%',100.),('DeltaK_50','도달한 전자의 누적 ΔK','cum_dK_eV','eV',1.),('Reached_N','각 셀의 도달 전자 수','reached','개',1.)]:
        m=u.pivot(index='low_eV',columns='k',values=var)
        b.matrix(name,fig('beam'),'50 mm · '+title,m.columns,bands,m.to_numpy()*factor,'K₀ (eV) ↓   /   k →',unit,'first_exit.csv','행은 초기 에너지 구간입니다. 첫 행이 0–2 eV, 마지막 행이 16–24 eV입니다.',name=='Reached_N')
    b.xy('Beam_cells',fig('beam'),'50 mm · 빔 히트맵 좌표별 값',
         [('k',u.k),small('K₀ low (eV)',u.low_eV),small('K₀ high (eV)',u.high_eV),
          ('Reach (%)',100*u.fraction),('Σ ΔK (eV)',u.cum_dK_eV),counts('Reached',u.reached),counts('N initial',u.N0)],
         'first_exit.csv','에너지 구간 경계, 도달률, 누적 ΔK와 셀별 분자·분모를 함께 제공합니다.','%, eV, 개')
    a=data('matched_k3')
    b.xy('Same_UID',fig('matched'),'같은 전자의 왕복 순번별 평균 에너지',
         [('Return k',np.arange(4))]+[(f'{g} mm (eV)',a.loc[a.gap_mm.eq(g)].sort_values('k').K_eV) for g in (45,50,55)],
         'matched_k3.csv','각 간극에서 k = 3까지 관측한 같은 전자들을 비교합니다.','eV')
    a=a[a.k==3]
    b.xy('Same_UID_k3',fig('matched'),'세 왕복의 누적 에너지 변화',
         [('Gap (mm)',a.gap_mm),('Σ W (eV)',a.cum_W_eV),('Σ C (eV)',a.cum_C_eV),('Σ ΔK (eV)',a.cum_dK_eV),counts('N',a.N_same_UID)],
         'matched_k3.csv','주황은 전기장 일, 파랑은 충돌 변화, 청록은 순변화입니다.','eV','A2:D4')
    a=data('control_pairs').query('history=="observed_previous" and gap_mm==50')
    assert len(a)==62 and np.allclose(a.second_W-a.control_W,a.Wdiff,atol=1e-8)
    b.xy('Pair_50',fig('control'),'50 mm · 출발 상태를 맞춘 62쌍',
         [('Control W (eV)',a.control_W),('Second W (eV)',a.second_W),
          ('Second higher (eV)',a.second_W.where(a.Wdiff>0)),('Control higher (eV)',a.second_W.where(a.Wdiff<0)),('Difference (eV)',a.Wdiff)],
         'control_pairs.csv','B열은 전체, C·D열은 원 그림의 주황·청록 계열입니다. 비교선은 Y = X입니다.','eV','A2:B63')
    a=data('control_sensitivity').query('history=="observed_previous" and phase_tol_T==0.025')
    b.xy('Pair_error',fig('control'),'두 번째 왕복과 대조 왕복의 평균 차이',
         [('Gap (mm)',a.gap_mm),('Mean ΔW (eV)',a.diff_eV),error('Error − (eV)',a.diff_eV-a.pair_q025_eV),
          error('Error + (eV)',a.pair_q975_eV-a.diff_eV),('P2.5 (eV)',a.pair_q025_eV),('P97.5 (eV)',a.pair_q975_eV),counts('Pairs',a.matched)],
         'control_sensitivity.csv','C·D는 비대칭 오차 폭입니다. E·F는 재표집한 평균 차이의 2.5 및 97.5 백분위수입니다.','eV','A2:D4')

def research(b,src):
    s=table(src/'research_report/scan.csv')
    b.xy('Discharge','research_report/discharge.png','플라즈마 밀도·고에너지 분율·이온화율',
        [('Gap (mm)',s.gap_mm),('Mean nₑ (10¹⁵ m⁻³)',s.n_e_m3/1e15),
         ('Center E ≥ 20 eV (%)',s.central_E_ge20eV_pct),('Ionization (10¹⁹ m⁻³ s⁻¹)',s.ionization_volume_m3s/1e19),
         ('Areal rate (10¹⁸ m⁻² s⁻¹)',s.ionization_area_m2s/1e18),status('Background (1=pass)',s.background_passed)],
         'research_report/scan.csv','각 열은 그림 축에 표시한 배율을 적용했습니다. SI 원값은 Plasma와 PowerIon을 참조하세요.','그림 축 단위','A2:E12')
    d=src/'50mm'
    with packed(d) as z:ion=load(z,'ioniz_xt')
    raw=payload(d,['work_sum_eV.npy'])['work_sum_eV.npy']
    power=scaled_work(raw,50,read(d/'measurement_summary.json')['duration_s'])
    assert ion.shape==power.shape
    fig='research_report/phase.png'
    for q,key,title,unit,source in [(power/1000,'Work_50','전자에 대한 전기장 일','kW/m³','work_sum_eV.npy'),
                      (ion/1.e20,'Ionization_50','전자 충돌 이온화율','10²⁰ m⁻³ s⁻¹','ioniz_xt.dat')]:
        b.matrix(key,fig,'50 mm · '+title,(np.arange(200)+.5)/200,np.linspace(0,50,len(q)),q,
            'x (mm) ↓   /   t/T →',unit,source,'측정 RF 1352–2351. 그림의 축 단위로 환산했습니다. 기준선은 12.5 mm와 37.5 mm입니다.')
    q=table(src/'research_report/phase_50mm.csv')
    assert np.allclose(np.trapezoid(power,dx=.05/(len(power)-1),axis=0),q.integrated_power_Wm2,atol=1e-7,rtol=1e-8)
    assert np.allclose(np.trapezoid(ion,dx=.05/(len(ion)-1),axis=0),q.integrated_ionization_m2s,rtol=1e-8)
    b.xy('Integrated_50',fig,'50 mm · 위상별 공간 적분',
        [curve('Phase t/T',q.phase_T),('Power (W/m²)',q.integrated_power_Wm2),('Ionization (m⁻² s⁻¹)',q.integrated_ionization_m2s)],
        'phase_50mm.csv','두 위상 행렬을 전극 사이에서 공간 적분한 검산용 곡선입니다.','W/m², m⁻² s⁻¹')
def compare_native(b,src):
    dens={};distrib={};bars={}
    for g in MEASURED:
        with packed(src/f'{g}mm') as z:
            dens[g]=load(z,'density')
            distrib[g]=(load(z,'eepf'),load(z,'ifed'))
            v=table(z.open('particle_balance.csv'))
            bars[g]=[sum(v[k].tolist())*factor/(AREA*(len(v)/FREQ)) for factor,kk in [
                (WEIGHT,['e_loss_lower','e_loss_upper','i_loss_lower','i_loss_upper']),
                (1.,['e_field_work_J','i_field_work_J','e_wall_energy_J','i_wall_energy_J'])] for k in kk]
    def figs(name):return [f'{g}mm/figures/{name}.png' for g in MEASURED]
    length=max(map(len,dens.values()))
    pad=lambda y:np.pad(y,(0,length-len(y)),constant_values=np.nan)
    for i,key,who in [(1,'Density_e','전자'),(2,'Density_i','이온')]:
        cols=[]
        for g,a in dens.items():
            cols.extend([curve(f'x · {g} mm (mm)',pad(a[:,0]*1000)),(f'{who} · {g} mm (m⁻³)',pad(a[:,i]))])
        b.xy(key,figs('density'),who+' 밀도 분포 · 간극 비교',cols,'density.dat','간극에 따라 격자가 다릅니다. 이웃한 X, Y 두 열씩 사용하세요.','m⁻³')
    for k,j,key,title,unit in [(0,1,'Native_EEPF','중앙 EEPF','eV⁻³ᐟ²'),(1,1,'IEDF_RF','상부 이온 에너지 분포','eV⁻¹'),(1,2,'IEDF_GND','하부 이온 에너지 분포','eV⁻¹')]:
        energy=distrib[30][k][:,0]
        assert all(np.array_equal(v[k][:,0],energy) for v in distrib.values())
        b.xy(key,figs('distributions'),title+' · 간극 비교',[curve('Energy (eV)',energy)]+[(f'{g} mm',a[k][:,j]) for g,a in distrib.items()],
             'ifed.dat' if k else 'eepf.dat','각 간극에서 마지막 20 RF만 사용합니다. 로그축에 표시되지 않는 0도 보존합니다.',unit)
    for idx,key,panel,title,unit in [(0,'Flux_gap','walls','단위 면적당 벽 손실','m⁻² s⁻¹'),(4,'Power_gap','power','전력 전달과 손실','W/m²')]:
        headers=['e lower','e upper','ion lower','ion upper'] if idx==0 else ['e field','ion field','e wall','ion wall']
        b.xy(key,figs(panel),title+' · 간극 비교',[('Gap (mm)',MEASURED)]+[(name,[bars[g][idx+j] for g in MEASURED]) for j,name in enumerate(headers)],
             'particle_balance.csv','1,000 RF 동안의 입자 수지와 에너지 수지로 계산했습니다.',unit)
def overview(src,out):
    b=Workbook(out,None,'20·25 mm 전자 소멸    /    30–80 mm는 각 1,000 RF 측정 상한에서 종료    /    전체 수렴 기준 미충족    /    75·80 mm는 복원 누적값 포함')
    comparison(b,src)
    beam(b,src)
    research(b,src)
    compare_native(b,src)
    return b.close()
def manifest(src,out,rows):
    figures=defaultdict(list)
    for item in rows:
        for f in item['figures']:figures[f].append((item['file'],item['sheet']))
    for p in (src/'comparison/figures').glob('example_50mm_*.png'):
        original=src/'50mm/figures'/p.name.removeprefix('example_50mm_')
        assert p.read_bytes()==original.read_bytes()
        figures[p.relative_to(src).as_posix()]=figures[original.relative_to(src).as_posix()]
    assert (src/'figures/progress.png').read_bytes()==(src/'comparison/figures/overview_progress.png').read_bytes()
    actual={p.relative_to(src).as_posix() for p in src.rglob('*.png')}
    assert actual==set(figures),actual.symmetric_difference(figures)
    catalog={'run':RUN,'figures':dict(sorted(figures.items())),'sheets':rows}
    (out/'origin').mkdir(exist_ok=True)
    (out/'origin/worksheets.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(len(figures),'PNG paths covered;',len(rows),'data sheets')
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    a=parser.parse_args()
    if a.output.exists() and any(a.output.iterdir()):parser.error('Choose an empty output directory.')
    assert read(a.source/'config.json')['frequency_Hz']==FREQ and read(a.source/'run.json')['id']==RUN
    rows=overview(a.source,a.output)
    for g in GAPS:rows.extend(gap_book(a.source,a.output,g))
    manifest(a.source,a.output,rows)
if __name__=='__main__':main()

