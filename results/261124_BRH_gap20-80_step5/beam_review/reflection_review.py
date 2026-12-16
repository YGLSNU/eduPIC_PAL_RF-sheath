"""Use the same raw archives and output path as beam_review.py."""
from beam_review import *

def reflection_review(folder,out):
    files=json.loads((folder/"files.json").read_text())
    events=[]; paired=[]; wave=[]; cohort=[]; cutoff=[]
    for gap in [45,50,55]:
        info,r,e,wall=read_tables(folder,gap,files)
        r=r.rename(columns={"W_field_eV":"W","dK_collision_parent_eV":"C","dK_staggered_eV":"dK"})
        near=r.near_fundamental.gt(0)
        r["Ncol"]=r.n_elastic+r.n_excitation+r.n_ionization
        r["inelastic"]=(r.n_excitation+r.n_ionization)>0
        contacts=r.uid.eq(r.uid.shift()) & np.isclose(r.start_t_s,r.end_t_s.shift(),rtol=0,atol=1e-12)
        firstpair,second=run_stats(r,near&r.Ncol.eq(0),contacts)
        # Event-local work includes reference-plane approach and departure.
        enc=e.sort_values(["uid","exit_t_s"]).reset_index(drop=True)
        for k,sel in [(1,firstpair.shift(-1,fill_value=False)),(2,second)]:
            pieces=enc[enc.uid.isin(r.loc[sel,"uid"])]
            for x in r[sel].itertuples():
                visits=pieces[(pieces.uid==x.uid)&(pieces.exit_t_s>x.start_t_s)&(pieces.exit_t_s<=x.end_t_s)]
                assert len(visits[visits.side==1])==1 and len(visits[visits.side==0])>=1
                w_ground=visits.loc[visits.side==0,"W_field_eV"].sum()
                w_top=visits.loc[visits.side==1,"W_field_eV"].sum()
                events.append(dict(gap_mm=gap,uid=x.uid,selection="strict_first" if k==1 else "strict_second_plus",
                    start_s=x.start_t_s,tau_RF=x.tau_RF,turn_end_phase=x.turn_end_phase,start_phase=x.start_phase,
                    visits=len(visits),Wtop_eV=w_top,Wground_eV=w_ground,Wother_eV=x.W-w_ground-w_top,Wtotal_eV=x.W))
        upper=enc[enc.side.eq(1)].copy()
        upper["k"]=upper.groupby("uid").cumcount()
        upper=upper.merge(r[["uid","end_t_s","Ncol","inelastic","W","C","dK"]],
                          left_on=["uid","exit_t_s"],right_on=["uid","end_t_s"],how="left",validate="one_to_one")
        complete=upper[(upper.k>0)&(upper.k<=2)].groupby("uid").end_t_s.count()
        sample=upper[(upper.k<=2)&upper.uid.isin(complete[complete==2].index)]
        per=sample.groupby("uid").agg(K0=("exit_K_staggered_eV","first"),K2=("exit_K_staggered_eV","last"))
        # A first recorded exit may itself end a return spanning the left boundary.
        # Differences below use only the next two observed records.
        work=sample[sample.k.gt(0)].groupby("uid").agg(
            inelastic=("inelastic","max"),ncol=("Ncol","sum"),dK=("dK","sum"),C=("C","sum"),W=("W","sum"))
        per=per.join(work)
        assert np.allclose(per.K2-per.K0,per.dK,atol=1.e-7)
        for lo,hi in [(0,2),(2,4),(4,6),(6,8),(8,12),(12,16),(16,24),(24,np.inf),(0,8),(8,np.inf)]:
            sub=per[(per.K0>=lo)&(per.K0<hi)]
            cohort.append(dict(gap_mm=gap,K0_low_eV=lo,K0_high_eV=hi,n=len(sub),mean_delta_K=sub.dK.mean(),
                mean_W=sub.W.mean(),mean_collision=sub.C.mean(),gain_fraction=sub.dK.gt(0).mean(),
                has_excitation_or_ionization=sub.inelastic.astype(bool).mean(),median_collisions=sub.ncol.median()))
        # Compare one to three bounces only on episodes observed through all three.
        a=pd.read_csv(folder/f"comparison/data/{gap}mm_episode_energy.csv.gz")
        for kmax in (2,3):
            sub=a[a.observed_run.isin(a[a.return_index==kmax].observed_run)]
            for k in range(kmax+1):
                x=sub[sub.return_index==k]
                paired.append(dict(gap_mm=gap,observed_through=kmax,k=k,episode_count=len(x),
                    distinct_UID=x.uid.nunique(),K_eV=x.K_eV.mean(),cum_dK_eV=x.delta_K_eV.mean(),
                    cum_W_eV=x.field_work_eV.mean(),cum_C_eV=x.collision_dK_eV.mean(),
                    gain_fraction=x.delta_K_eV.gt(0).mean() if k else np.nan))
        core=next((folder/f"{gap}mm").glob("*_core.zip"))
        assert file_sha(core)==files[core.relative_to(folder).as_posix()]["sha256"]
        with zipfile.ZipFile(core) as z:
            with z.open("ne_xt.dat") as f:ne=np.loadtxt(f)
            with z.open("ni_xt.dat") as f:ni=np.loadtxt(f)
            with z.open("pot_xt.dat") as f:top=np.loadtxt(f)[-1]
            assert ne.shape[1]==200 and np.argmax(top) in (0,199)
        for cut in [.7,.8,.9]:
            # Phase-averaged density-ratio boundary, a proxy for the sheath motion.
            dens=np.divide(ne,ni,out=np.full_like(ne,np.nan),where=ni>0)[::-1]
            idx=np.argmax(dens>=cut,axis=0)
            assert (idx>0).all() and (idx<len(dens)/2).all()
            j=np.arange(ne.shape[1])
            below=dens[idx-1,j];above=dens[idx,j]
            width=(idx-1+(cut-below)/(above-below))*gap/(len(dens)-1)
            phase=(j+.5)/len(j)
            for t,v,s in zip(phase,top,width):wave.append(dict(gap_mm=gap,ratio=cut,phase=t,Vtop_V=v,width_mm=s))
            cutoff.append(dict(gap_mm=gap,ratio=cut,phase_max=phase[np.argmax(width)],
                               max_mm=width.max(),width_ref_mm=gap/4,
                               width_p375_mm=np.interp(.375,phase,width),width_p500_mm=np.interp(.50,phase,width),
                               width_p625_mm=np.interp(.625,phase,width)))
        print(gap,len(per),flush=True)
    for name,table in [("reflection_work",events),("candidate_matched",paired),("sheath_proxy",wave),
                       ("k2_collision",cohort),("sheath_sensitivity",cutoff)]:
        pd.DataFrame(table).to_csv(out/(name+".csv"),index=False,float_format="%.11g")
if __name__=="__main__":
    reflection_review(Path(sys.argv[1]),Path(sys.argv[2]))
