"""Derive two independent edge definitions, 4-RF tracks, and event-only strict runs."""
from extract import *
from scipy.signal import savgol_filter
import itertools
def edge(q,dx):
    """Length of positive q from the wall. Linear first zero of the piecewise linear field."""
    k=(q<=0).argmax(0)
    assert (k>0).all() and (k<len(q)).all(), k
    a=q[k-1,np.arange(200)];b=q[k,np.arange(200)]
    return (k-1+a/(a-b))*dx
def diff(x,f):
    return (np.roll(x,-1)-np.roll(x,1))*(100*f*1e-3)
def maps(m,b):
    L=m['gap'];f=m['freq_MHz']*1e6
    dx=L/(m['nx']-1)
    E,ne,ni,I=[b[k] for k in ['E','ne','ni','I']]
    phase=(np.arange(200)+.5)/200 + .5/m['nsteps']
    assert (ni>0).all() and (E[0]<-100).all() and (E[-1]>100).all()
    x=np.linspace(0,L,len(I))
    ionavg=np.trapezoid(I,x,axis=0)/L
    d=dict(phase_RF=phase,phase_deg=phase*360,time_ns=phase*1e9/f,V_RF_V=b['V'],Rion_xmean_m3s=ionavg,E_mid_Vm=E[len(I)//2])
    for typ,walls in [('E100',(-E-100,E[::-1]-100)),('N80',(.80-ne/ni,(.80-ne/ni)[::-1]))]:
        lo,up=(edge(q,dx) for q in walls)
        assert np.all(lo+up<=L+1e-6)
        for col,val in [('x_ground_mm',lo),('x_powered_mm',L-up),('s_powered_mm',up),('u_powered_ms',diff(up,f)),('u_ground_ms',diff(lo,f)),('u_powered_sg9_ms',diff(savgol_filter(up,9,3,mode='wrap'),f)),('power_edge_past_mid', (up>L/2).astype(int)),('ground_edge_past_mid',(lo>L/2).astype(int))]:
            d[typ+'_'+col]=val
    return pd.DataFrame(d)
def phase_at(x,ph,key):
    return np.interp(x,ph.phase_RF,ph[key],period=1)
def events(e,ph,m,off=0):
    a=e.copy()
    f=m['freq_MHz']*1e6
    for k in ['entry','turn','exit']:
        a[k+'_RF']=(a[k+'_t_s']-m['t0'])*f-off
    a['plane_mm']=np.where(a.side==1,.75,.25)*m['gap']
    a['turn_phase_RF']=a.turn_RF%1
    for meth in ['N80','E100']:
        a[meth+'_u_turn_ms']=np.where(a.side==1,phase_at(a.turn_phase_RF,ph,meth+'_u_powered_ms'),phase_at(a.turn_phase_RF,ph,meth+'_u_ground_ms'))
    return a
def qualify(st,evt,m,ph):
    f=m['freq_MHz']*1e6
    a=st.copy()
    a['start_RF']=(a.start_t_s-m['t0'])*f
    a['end_RF']=(a.end_t_s-m['t0'])*f
    a['order']=a.groupby('run').cumcount()+1
    a['length']=a.groupby('run').uid.transform('size')
    e=events(evt,ph,m)
    empty=pd.DataFrame(columns=['run','uid','n_returns','start_RF','end_RF','sum_W_eV'])
    if a.empty:return a,e,empty
    assert (a.n_elastic+a.n_excitation+a.n_ionization==0).all() and a.tau_RF.between(.9,1.1).all()
    assert (a.length>=2).all() and abs(a.dK_staggered_eV-a.W_field_eV).max()<1e-7
    a['key']=np.rint(a.start_RF*m['nsteps']).astype(int)
    a['key2']=np.rint(a.end_RF*m['nsteps']).astype(int)
    e['key']=np.rint(e.exit_RF*m['nsteps']).astype(int)
    eu=e[e.side==1].set_index(['uid','key'])
    assert eu.index.is_unique
    for k,col in [('key','start'),('key2','end')]:
        idx=pd.MultiIndex.from_arrays([a.uid,a[k]],names=['uid','key'])
        merged=eu.reindex(idx)
        a['K_'+col+'_eV']=merged.exit_K_staggered_eV.values
        a['seq_'+col]=merged.sequence.values
    wrong=a.K_start_eV.isna() | a.K_end_eV.isna()
    if wrong.any():print('edge-censored exits',m['tag'],sum(wrong))
    a['residual_eV']=a.K_end_eV-a.K_start_eV-a.dK_staggered_eV
    assert wrong.all() or a.residual_eV.abs().max()<1e-6
    a=a.drop(columns=['key','key2'])
    out=a.groupby('run',as_index=False).agg(uid=('uid','first'),n_returns=('uid','size'),start_RF=('start_RF','first'),end_RF=('end_RF','last'),K_start_eV=('K_start_eV','first'),K_end_eV=('K_end_eV','last'),sum_W_eV=('W_field_eV','sum'),mean_tau_RF=('tau_RF','mean'),seq_start=('seq_start','first'),seq_end=('seq_end','last'))
    # pandas first() skips NA; preserve the unobserved exit at the beginning of the epoch.
    if wrong.any():
        first=a.drop_duplicates('run').set_index('run')
        for col in ['K_start_eV','seq_start']:out[col]=out.run.map(first[col])
    assert ((out.K_end_eV-out.K_start_eV-out.sum_W_eV).abs().dropna()<1e-6).all()
    out=out.sort_values(['n_returns','start_RF'],ascending=[False,True])
    both=e.merge(out[['uid','run','start_RF','end_RF']],on='uid',how='inner')
    both=both[(both.exit_RF>=both.start_RF-1e-7)&(both.exit_RF<=both.end_RF+1e-7)].sort_values(['run','sequence'])
    both['turn_rel_RF']=both.turn_RF-both.start_RF
    both['entry_rel_RF']=both.entry_RF-both.start_RF
    both['exit_rel_RF']=both.exit_RF-both.start_RF
    both=both.drop(columns=['key'])
    return a,both,out
def choose(m,p,phase,st,override=None):
    f=m['freq_MHz']*1e6
    a=pd.read_pickle(p/'trajectory.pkl')
    e=pd.read_pickle(p/'encounters.pkl').sort_values(['uid','turn_t_s'])
    r=pd.read_pickle(p/'returns.pkl').sort_values(['uid','start_t_s'])
    r['start_RF']=(r.start_t_s-m['t0'])*f
    r['end_RF']=(r.end_t_s-m['t0'])*f
    r['collisions']=r.n_elastic+r.n_ionization+r.n_excitation
    r['strict']=pd.MultiIndex.from_frame(r[['uid','start_t_s','side']]).isin(pd.MultiIndex.from_frame(st[['uid','start_t_s','side']])).astype(int)
    e['turn_RF']=(e.turn_t_s-m['t0'])*f
    cand=[];start=m['nsteps']
    for offset in [0,1]:
        left=offset*start+1;right=left+4*start-16
        ix=a.step.between(left,right)
        count=a.uid[ix].value_counts()
        full=count.index[count.eq(2000)]
        mins=(left/start);maxs=(right/start)
        sub=e[e.turn_RF.between(mins,maxs)&e.uid.isin(full)]
        alt=sub.groupby('uid').side.diff().abs().groupby(sub.uid).sum()
        hits=sub.uid.value_counts()
        sr=r[(r.side==1)&(r.start_RF>=mins)&(r.end_RF<=maxs)&r.uid.isin(full)]
        near=sr[sr.near_fundamental==1];fr=near[near.collisions==0]
        # No energy or energy-gain criterion in this ordering.
        score=pd.DataFrame(dict(strict=sr.groupby('uid').strict.sum(),near=near.uid.value_counts(),alternate=alt,free=fr.uid.value_counts(),turns=hits,upper=sr.uid.value_counts()),index=full).fillna(0).astype(int)
        score['uid']=score.index;score['offset']=offset
        cand.append(score.reset_index(drop=True))
    cand=pd.concat(cand)
    cand['complete']=(cand.strict>=2).astype(int)
    cand=cand.sort_values(['complete','strict','near','alternate','free','upper','turns','offset','uid'],ascending=[False]*7+[True,True])
    if not len(cand):raise ValueError('No continuous four-period track')
    c=cand.iloc[0] if override is None else cand[cand.uid==override].iloc[0]
    uid,off=int(c.uid),int(c.offset)
    q=a[(a.uid==uid)&a.step.between(off*start+1,(off+4)*start)].copy()
    q['t_RF']=q.step/start-off
    q['t_x_ns']=q.t_RF*1e9/f
    q['t_K_RF']=q.t_RF+.5/start
    q['t_K_ns']=q.t_K_RF*1e9/f
    q['x_mm']=q.x_m*1e3
    q['x_cm']=q.x_m*1e2
    q['K_eV']=q.E_staggered_eV
    q['Kx_eV']=.5*9.10938356e-31*q.vx_staggered_ms**2/1.60217662e-19
    q['deltaW_eV']=q.W_cumulative_eV-q.W_cumulative_eV.iloc[0]
    q['deltaC_eV']=q.C_parent_cumulative_eV-q.C_parent_cumulative_eV.iloc[0]
    q['residual_eV']=q.K_eV-q.K_eV.iloc[0]-q.deltaW_eV-q.deltaC_eV
    assert q.residual_eV.abs().max()<1e-6
    q=q['t_RF x_mm K_eV t_K_RF t_x_ns t_K_ns x_cm vx_staggered_ms Kx_eV deltaW_eV deltaC_eV uid t_s step residual_eV'.split()]
    r=r[(r.uid==uid)&(r.start_RF>=off+1/start)&(r.end_RF<=off+4-15/start)].copy()
    r.start_RF-=off;r.end_RF-=off
    e=events(e[(e.uid==uid)&e.turn_RF.between(off+1/start,off+4-15/start)],phase,m,off)
    e['x_track_interp_mm']=np.interp(e.turn_RF,q.t_RF,q.x_mm)
    return q,e,r,c,cand
def work(p):
    m=readj(p/'info.json')
    ph=maps(m,np.load(p/'native.npz'))
    st,ev,seq=qualify(pd.read_pickle(p/'strict.pkl'),pd.read_pickle(p/'allturns.pkl'),m,ph)
    q,e,r,c,cand=choose(m,p,ph,st)
    f=m['freq_MHz']*1e6
    four=pd.concat([ph.assign(t_RF=ph.phase_RF+j,t_ns=(ph.phase_RF+j)*1e9/f) for j in range(4)],ignore_index=True)
    match=r[r.side==1]
    m.update(uid=c.uid,offset=c.offset,n_electron_turns=len(e),alternations=c.alternate,complete_upper=len(match),strict_in4=c.strict,free_near_in4=c.free,near_in4=c.near,track_RF1=m['first']+c.offset,track_RF4=m['first']+c.offset+3,
             Kmin=q.K_eV.min(),Kmax=q.K_eV.max(),Knet=q.K_eV.iloc[-1]-q.K_eV.iloc[0],W4=q.deltaW_eV.iloc[-1],C4=q.deltaC_eV.iloc[-1],max_residual_eV=q.residual_eV.abs().max(),max_streak=0 if not len(seq) else seq.iloc[0].n_returns,strict_positive=int((seq.sum_W_eV>0).sum()),strict_negative=int((seq.sum_W_eV<0).sum()),center_ge100_pct=(ph.E_mid_Vm.abs()>=100).mean()*100,ion_mean_m3s=ph.Rion_xmean_m3s.mean(),ion_peak_m3s=np.load(p/'native.npz')['I'].max(),n_candidate_uids=cand.uid.nunique(),complete_strict_traces=int(cand.loc[cand['complete']==1,'uid'].nunique()))
    for met in ['E100','N80']:
        v=ph[met+'_u_powered_ms'];s=ph[met+'_s_powered_mm']
        m.update({met+'_max_u_ms':v.max(),met+'_min_u_ms':v.min(),met+'_smin_mm':s.min(),met+'_smax_mm':s.max(),met+'_maxjump_mm':np.abs(s-np.roll(s,1)).max(),met+'_pastmid_bins':int(ph[met+'_power_edge_past_mid'].sum())})
    out=p/'tables';out.mkdir(exist_ok=True)
    for name,fr in [('Phase',ph),('Sheath4T',four),('Track',q),('Turns',e),('Returns',r),('Strict',st),('StrictContacts',ev),('AllRuns',seq),('Selection',cand)]:
        fr.to_pickle(out/(name+'.pkl'))
    if m['tag']=='60_15':
        for name,fr in zip(['TrackAlt','TurnsAlt','ReturnsAlt'],choose(m,p,ph,st,191823)[:3]):fr.to_pickle(out/(name+'.pkl'))
    savej(m,p/'summary.json')
    print(p.name,int(c.uid),int(c.offset),'turns',len(e),'alt',c.alternate,'near',c.near,'strict',c.strict,'Kmax',round(m['Kmax'],1),'s-max',np.round([m['E100_max_u_ms']*1e-6,m['N80_max_u_ms']*1e-6],2),'center',m['center_ge100_pct'],'%','all pos / all',m['strict_positive'],m['strict_runs'],flush=True)
if __name__=='__main__':
    for meta in sorted(Path('cache').glob('*/info.json')):work(meta.parent)
