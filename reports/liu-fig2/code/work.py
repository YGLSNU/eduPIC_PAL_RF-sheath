"""Condition the work between entry and exit on phase-averaged edge motion at the actual electron reversal."""
from tables import *
def groupwork():
    rows=[];bins=[];bud=[]
    brands=['1356_50','60_14','60_15']
    for m in cases():
        tag=m['tag'];n=name(m)
        e=load(tag,'StrictContacts');s=load(tag,'AllRuns')
        if not len(e):continue
        # The first powered exit starts a run. Its preceding encounter is outside the energy budget.
        e=e[e.exit_rel_RF>1e-7].copy()
        assert e.entry_rel_RF.min()>0 and e.dK_collision_parent_eV.abs().max()<1e-7
        assert not e.duplicated(['uid','sequence']).any()
        totals=e.groupby('run').W_field_eV.sum()
        for _,a in s.iterrows():
            v=totals[a.run]
            bud.append(dict(case=n,run=int(a.run),uid=int(a.uid),n_returns=a.n_returns,dK_eV=a.sum_W_eV,encounter_W_eV=v,outside_W_eV=a.sum_W_eV-v))
        for meth in ['E100','N80']:
            velocity=e[meth+'_u_turn_ms']
            for side in ['both','powered','ground']:
                for phase in ['expansion','contraction']:
                    ok=velocity.gt(0) if phase=='expansion' else velocity.lt(0)
                    if side!='both':ok&=e.side.eq(int(side=='powered'))
                    W=e.loc[ok,'W_field_eV'];v=velocity[ok]
                    rows.append(dict(case=n,criterion=meth,electrode=side,motion=phase,encounters=len(W),mean_W_eV=W.mean(),median_W_eV=W.median(),positive_pct=(W>0).mean()*100,mean_speed_ms=v.mean(),p25_W_eV=W.quantile(.25),p75_W_eV=W.quantile(.75)))
        if tag in brands:
            hist,edges=np.histogram(s.sum_W_eV,bins=np.arange(-16,16.25,.5))
            assert hist.sum()==len(s)
            for j,k in enumerate(hist):bins.append(dict(case=n,left_eV=edges[j],right_eV=edges[j+1],runs=k,fraction_pct=k/len(s)*100))
    return [pd.DataFrame(y) for y in (rows,bud,bins)]
if __name__=='__main__':
    g,b,h=groupwork()
    q=g[g.case.isin(['13p56MHz_50mm','60MHz_14mm','60MHz_15mm'])&g.electrode.eq('both')]
    print(q[['case','criterion','motion','encounters','mean_W_eV','positive_pct']].round(4).to_string(index=False))
    print(b.groupby('case')[['dK_eV','encounter_W_eV','outside_W_eV']].mean().round(3))
    for n,f in zip(['WorkByMotion','RunBudget','Histogram'],[g,b,h]):save_csv(CSV,n,f)
