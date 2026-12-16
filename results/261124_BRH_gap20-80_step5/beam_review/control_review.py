"""Match strict second returns to other no-collision 1T returns by launch state.
Usage: python control_review.py path/to/261124_BRH_gap20-80_step5 output_dir
Dependencies: beam_review.py, scipy, numpy, pandas.
"""
from beam_review import *
from scipy.optimize import linear_sum_assignment

def prepare(root,g):
    info,r,e,wall=read_tables(root,g,json.loads((root/'files.json').read_text()))
    z=e[e.side==1].set_index(['uid','exit_t_s'])
    cols=['exit_K_staggered_eV','exit_Ex_staggered_eV']
    start=z[cols].reindex(pd.MultiIndex.from_arrays([r.uid,r.start_t_s]))
    r['K']=start[cols[0]].to_numpy()
    r['Kx']=start[cols[1]].to_numpy()
    r['W']=r.W_field_eV
    touches=r.uid.eq(r.uid.shift()) & np.isclose(r.start_t_s,r.end_t_s.shift(),rtol=0,atol=1e-12)
    free=(r.n_elastic+r.n_excitation+r.n_ionization)==0
    qualifies=free & r.near_fundamental.eq(1)
    second,repeat=run_stats(r,qualifies,touches)
    mask=second.shift(-1,fill_value=False)|repeat
    assert (r.loc[second,'consecutive_returns']>=2).all()
    selected=r[second].copy()
    assert selected.uid.is_unique and selected.Kx.notna().all()
    controls=r[qualifies&(~mask)&r.Kx.notna()&~r.uid.isin(r[mask].uid)].copy()
    controls['has_previous']=touches[controls.index]
    return selected,controls

def match(a,b,w):
    # Exactly one control per distinct UID, best eligible event per UID.
    widths=np.array([.025,.25,.5])*w
    d=np.array([a[c].to_numpy()[:,None]-b[c].to_numpy() for c in ['start_phase','Kx','K']])
    d[0]=(d[0]+.5)%1-.5
    uids,rev=np.unique(b.uid.to_numpy(),return_inverse=True)
    z=d/widths[:,None,None]
    ok=(np.abs(z)<=1).all(axis=0)
    cost=(z*z).sum(axis=0)
    high=1.e6;dummy=10000.
    grid=np.full((len(a),len(uids)+len(a)),high)
    grid[:,len(uids):]=dummy
    choices=np.full((len(a),len(uids)),-1,dtype=int)
    for i,j in zip(*np.where(ok)):
        c=rev[j]
        if cost[i,j]<grid[i,c]:grid[i,c]=cost[i,j];choices[i,c]=j
    i,c=linear_sum_assignment(grid)
    use=c<len(uids);i,c=i[use],c[use]
    j=choices[i,c]
    assert (j>=0).all()
    x=pd.DataFrame()
    for t,frame in [('second',a.iloc[i]),('control',b.iloc[j])]:
        for key in ['uid','start_t_s','start_phase','Kx','K','tau_RF','W','turn_end_phase']:
            x[t+'_'+key]=frame[key].to_numpy()
    x['Wdiff']=x.second_W-x.control_W
    x['phase_diff'],x['Kx_diff'],x['K_diff']=d[:,i,j]
    assert x.second_uid.is_unique and x.control_uid.is_unique and len(set(x.second_uid)&set(x.control_uid))==0
    return x

def run_comparison(root,out):
    rows=[];examples=[]
    for g in (45,50,55):
        a,b=prepare(root,g)
        for mode,bb in [('observed_previous',b[b.has_previous]),('all_isolated',b)]:
            for w in (.5,1,2):
                x=match(a,bb,w)
                row=dict(gap_mm=g,history=mode,phase_tol_T=.025*w,Kx_tol_eV=.25*w,K_tol_eV=.5*w,
                         second_events=len(a),control_events=len(bb),control_UIDs=bb.uid.nunique(),matched=len(x),
                         all_second_W_eV=a.W.mean(),all_control_W_eV=bb.W.mean(),
                         matched_second_W_eV=x.second_W.mean(),matched_control_W_eV=x.control_W.mean(),
                         diff_eV=x.Wdiff.mean(),median_diff_eV=x.Wdiff.median(),positive_difference=(x.Wdiff>0).sum(),
                         mean_abs_phase_diff_T=x.phase_diff.abs().mean(),mean_abs_Kx_diff_eV=x.Kx_diff.abs().mean(),mean_abs_K_diff_eV=x.K_diff.abs().mean())
                if len(x)>1:
                    rng=np.random.default_rng(260261+g)
                    diff=x.Wdiff.to_numpy()
                    boots=diff[rng.integers(len(x),size=(10000,len(x)))].mean(axis=1)
                    row['pair_q025_eV'],row['pair_q975_eV']=np.quantile(boots,[.025,.975])
                rows.append(row)
                if w==1:
                    x.insert(0,'history',mode);x.insert(0,'gap_mm',g);examples.append(x)
        print(g,len(a),len(b),flush=True)
    out.mkdir(exist_ok=True,parents=True)
    pd.DataFrame(rows).to_csv(out/'control_sensitivity.csv',index=False,float_format='%.11g')
    pd.concat(examples,ignore_index=True).to_csv(out/'control_pairs.csv',index=False,float_format='%.11g')
def plot(out,images):
    from beam_figures import plt,save,setup,teal,navy,orange,gray
    values=pd.read_csv(out/'control_sensitivity.csv')
    frame=values.query('history=="observed_previous" and phase_tol_T==0.025')
    pairs=pd.read_csv(out/'control_pairs.csv').query('history=="observed_previous" and gap_mm==50')
    fig,(ax,b)=plt.subplots(1,2,figsize=(11.3,4.15),layout='constrained')
    for item in (ax,b):setup(item)
    lo=min(pairs.second_W.min(),pairs.control_W.min())-.1
    hi=max(pairs.second_W.max(),pairs.control_W.max())+.1
    ax.plot([lo,hi],[lo,hi],ls='--',color=navy,lw=1)
    ax.axhline(0,c=gray,lw=.6);ax.axvline(0,c=gray,lw=.6)
    for label,ink,select in [('두 번째가 큼',orange,pairs.Wdiff>0),('대조가 큼',teal,pairs.Wdiff<0)]:
        ax.scatter(pairs.control_W[select],pairs.second_W[select],s=25,alpha=.85,color=ink,label=f'{label}  {select.sum()}쌍')
    ax.set(xlim=(lo,hi),ylim=(lo,hi),xlabel='대조 왕복의 일 (eV)',ylabel='두 번째 왕복의 일 (eV)',title='50 mm  |  출사 상태를 맞춘 62쌍')
    ax.legend(loc='upper left',fontsize=9,frameon=False)
    b.axhline(0,c=navy,lw=.8)
    for i,q in enumerate(frame.itertuples()):
        c=orange if q.gap_mm==50 else teal
        b.errorbar(i,q.diff_eV,yerr=[[q.diff_eV-q.pair_q025_eV],[q.pair_q975_eV-q.diff_eV]],fmt='o',c=c,capsize=6,lw=2)
        b.text(i+.08,q.diff_eV+.015,f'{q.diff_eV:+.3f}',color=navy,fontsize=10,va='bottom')
    b.set(xticks=[0,1,2],xticklabels=[f'{q.gap_mm} mm  ({q.matched}쌍)' for q in frame.itertuples()],
          xlim=(-.5,2.6),ylim=(-.55,.93),ylabel='두 번째 일 − 대조 왕복의 일 (eV)',title='짝별 차이의 평균과 재표집 범위')
    images.mkdir(parents=True,exist_ok=True)
    save(fig,images/'control.png')
if __name__=='__main__':
    run_comparison(Path(sys.argv[1]),Path(sys.argv[2]))
    if len(sys.argv)>3:plot(Path(sys.argv[2]),Path(sys.argv[3]))
