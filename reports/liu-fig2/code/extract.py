"""Liu Fig. 2 comparison, eduPIC archive input. Does not call a solver."""
from pathlib import Path
from zipfile import ZipFile
import io,sys,re,hashlib,json,gzip
import numpy as np, pandas as pd
def sha(b):return hashlib.sha256(b).hexdigest()
def readj(p):return json.loads(Path(p).read_text())
def savej(d,p):Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2,default=lambda x:x.item(),allow_nan=False)+'\n')
def tab(z,k):return np.loadtxt(io.BytesIO(z.read(k+'_xt.dat')))
def stage(parent,g,mhz):
    d=parent/f'{g}mm'
    cf=pd.read_csv(parent/'collisionfree_review/collisionfree_gap_summary.csv').set_index('gap_mm').loc[g]
    tag=('1356' if mhz==13.56 else '60')+f'_{g:02d}'
    p=Path('cache')/tag;p.mkdir(exist_ok=True,parents=True)
    if (p/'info.json').exists() and (p/'allturns.pkl').exists():return
    s=readj(d/'status.json')
    if not s['measured_RF']:return
    f=mhz*1e6
    ms=readj(d/'measurement_summary.json')
    core=next(d.glob('*_core.zip'))
    with ZipFile(core) as z:
        log=z.read('info.txt').decode()
        nt=int(re.search(r'time steps / period\s+=\s+(\d+)',log)[1])
        blocks=json.loads(z.read('block_windows.json'))['blocks']
        t0=blocks[0]['input']['time_seconds'] if 'input' in blocks[0] else s['measurement_start_time_s']
        ion=tab(z,'ioniz');field=tab(z,'efield');pot=tab(z,'pot')
        assert pot.shape==ion.shape==field.shape==(s['grid_points'],200)
        assert (ion>=0).all() and np.all(np.isfinite(field))
        assert blocks[0]['RF_first']==ms['first_RF']==cf.RF_first and blocks[-1]['RF_last']==ms['last_RF']==cf.RF_last
        assert all(a['RF_last']+1==b['RF_first'] for a,b in zip(blocks,blocks[1:]))
        assert sum(b['RF_last']-b['RF_first']+1 for b in blocks)==cf.measured_RF==ms['measured_RF']==s['measured_RF']
        assert abs(t0*f-ms['first_RF']+1)<1e-4
        assert nt==8000 and np.max(abs(pot[0]))<1e-5
        expected=250*np.cos(2*np.pi*np.arange(1,nt+1)/nt).reshape(200,-1).mean(1)
        err=max(abs(pot[-1]-expected))
        assert err<.1,err
        np.savez(p/'native.npz',I=ion,E=field,V=pot[-1],ne=tab(z,'ne'),ni=tab(z,'ni'))
    mmeta=[]
    for a in sorted(d.glob('*_BRH_data*.zip')):
        with ZipFile(a) as z:
            if 'payload_manifest.json' in z.namelist():
                man=json.loads(z.read('payload_manifest.json'))
                if all((d/file).is_file() for file in man['archives']):
                    mmeta.append(man)
    # Some historical archives also contain an earlier snapshot. Only use the final epoch.
    m=max(mmeta,key=lambda x:x['files']['brh_roundtrips.csv.gz']['bytes'])
    used={}
    def get(name):
        k=name if name.endswith('.json') else 'brh_'+name+'.csv.gz'
        n=m['files'][k]; parts={}
        for ar in m['archives']:
            with ZipFile(d/ar) as z:
                for c in n['parts']:
                    if c['path'] in z.namelist():parts[c['path']]=z.read(c['path'])
        data=b''.join(parts[c['path']] for c in n['parts'])
        assert sha(data)==n['sha256'] and len(data)==n['bytes']
        used[k]=n['sha256']
        return data
    if 'measurement_summary.json' in m['files']:
        assert json.loads(get('measurement_summary.json'))['measured_RF']==s['measured_RF']
    def unpack(name):
        return pd.read_csv(io.BytesIO(get(name)),compression='gzip',float_precision='round_trip')
    if (p/'info.json').exists():
        old=readj(p/'info.json')
        assert old['core_sha256']==sha(core.read_bytes())
        st=pd.read_pickle(p/'strict.pkl')
        enc=unpack('encounters')
        assert used['brh_encounters.csv.gz']==old['checked']['brh_encounters.csv.gz']
        selected=enc[enc.uid.isin(st.uid)]
        selected.to_pickle(p/'allturns.pkl')
        print(tag,'strict contacts',len(selected),flush=True)
        return
    a=unpack('trajectories')
    a['step']=np.rint((a.t_s-t0)*nt*f).astype('int64')
    assert ((a.step-1)%16==0).all() and a.step.min()==1
    assert a.x_m.between(0,g/1000).all() and a.E_staggered_eV.min()>=0
    a=a.sort_values(['uid','step'])
    assert not a.duplicated(['uid','step']).any()
    assert (a.groupby('uid').step.diff().dropna()==16).all()
    a.to_pickle(p/'trajectory.pkl')
    ids=a.uid.unique()
    returns=unpack('roundtrips')
    assert not returns.duplicated(['uid','side','start_t_s']).any()
    up=returns[returns.side==1].sort_values(['uid','start_t_s']).copy()
    assert len(up)==cf.all_upper_returns,(len(up),cf.all_upper_returns)
    good=(up.near_fundamental==1)&((up.n_elastic+up.n_excitation+up.n_ionization)==0)
    cont=good&good.shift(fill_value=False)&up.uid.eq(up.uid.shift())&np.isclose(up.start_t_s,up.end_t_s.shift(),atol=1e-12,rtol=0)
    up['run']=(good&~cont).cumsum()
    goodrows=up[good].copy()
    strict=goodrows[goodrows.groupby('run').run.transform('size')>=2].copy()
    assert strict.run.nunique()==cf.collisionfree_observed_runs_ge2
    strict.to_pickle(p/'strict.pkl')
    for name,fr in [('returns',returns),('encounters',unpack('encounters'))]:
        k='start_t_s' if name=='returns' else 'entry_t_s'
        if name=='encounters':fr[fr.uid.isin(strict.uid)].to_pickle(p/'allturns.pkl')
        near=fr[fr.uid.isin(ids)&(fr[k]<a.t_s.max())].copy()
        near.to_pickle(p/(name+'.pkl'))
        if name=='returns':
            nn=strict[strict.uid.isin(ids)&(strict.start_t_s<a.t_s.max())]
    meta=dict(tag=tag,run=parent.name,gap=g,freq_MHz=mhz,t0=t0,nsteps=nt,dt=1/f/nt,phase_err_V=err,nx=len(ion),status=cf.status,
        first=int(cf.RF_first),last=int(cf.RF_last),count=int(cf.measured_RF),sample_UIDs=len(ids),ntraj=len(a),max_step=int(a.step.max()),max_track_steps=int(a.groupby('uid').size().max()),strict_runs=strict.run.nunique(),strict_overlap=len(nn),upper_returns=len(up),core=core.name,core_sha256=sha(core.read_bytes()),parts=m['archives'],checked=used)
    savej(meta,p/'info.json')
    print(tag,len(ids),a.step.min(),a.step.max(),meta['max_track_steps'],'rate',meta['strict_runs'],'overlap',len(nn),'max ion',ion.max()/1e20,'Ix avg',ion.mean()/1e20,'phase diff',err,flush=True)
if __name__=='__main__':
    L,H=map(Path,sys.argv[1:3])
    for parent,g,mhz in [(L,75,13.56),(L,80,13.56),(L,50,13.56),(H,14,60),(H,15,60)]+[(H,g,60) for g in [12,20,19,13,16,17,18]]+[(L,g,13.56) for g in range(30,81,5)]:
        if (parent/f'{g}mm'/'measurement_summary.json').is_file():
            stage(parent,g,mhz)
