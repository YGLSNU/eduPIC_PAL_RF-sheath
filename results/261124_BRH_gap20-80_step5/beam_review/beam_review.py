"""Recreate the gap and beam analysis from the original per-gap multipart ZIPs.
Usage: python beam_review.py path/to/261124_BRH_gap20-80_step5 output_dir
Python 3.11+, NumPy, pandas. No PIC run or changes to archives.
"""
from pathlib import Path
import io, hashlib, json, sys, zipfile
import numpy as np
import pandas as pd

def file_sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def read_tables(folder, gap, inventory):
    directory = folder / f"{gap}mm"
    first = next(directory.glob("*BRH_data_p01.zip"))
    with zipfile.ZipFile(first) as z:
        manifest = json.loads(z.read("payload_manifest.json"))
    names = ["brh_roundtrips.csv.gz","brh_encounters.csv.gz","brh_wall_e.csv.gz","measurement_summary.json"]
    required = {piece["path"] for name in names for piece in manifest["files"][name]["parts"]}
    members = {}
    for archive in manifest["archives"]:
        path = directory / archive
        key = path.relative_to(folder).as_posix()
        assert file_sha(path)==inventory[key]["sha256"],key
        with zipfile.ZipFile(path) as z:
            assert manifest==json.loads(z.read("payload_manifest.json"))
            for n in required.intersection(z.namelist()):
                assert n not in members
                members[n] = z.read(n)
    def block(name):
        info = manifest["files"][name]
        data = b"".join(members.pop(p["path"]) for p in info["parts"])
        assert len(data)==info["bytes"] and hashlib.sha256(data).hexdigest()==info["sha256"]
        return data
    def read_csv(name,columns=None):
        return pd.read_csv(io.BytesIO(block(name)),compression="gzip",float_precision="round_trip",usecols=columns)
    info = json.loads(block("measurement_summary.json"))
    assert info["measured_RF"]==1000 and info["last_RF"]-info["first_RF"]==999
    r = read_csv(names[0]).query("side == 1").sort_values(["uid","start_t_s"]).reset_index(drop=True)
    columns = ["uid","side","exit_t_s","exit_K_staggered_eV","exit_Ex_staggered_eV","W_field_eV"]
    e = read_csv(names[1],columns)
    wall = read_csv(names[2],["uid","t_s"]).set_index("uid").t_s
    assert wall.index.is_unique
    assert len(r)==info["powered_side_returns"]
    assert not r.duplicated(["uid","start_t_s"]).any()
    return info, r, e, wall

def summary(x):
    if len(x)==0:
        return dict(n=0)
    return dict(n=len(x),uids=x.uid.nunique(),K0_eV=x.K0.mean(),Kx0_eV=x.Ex0.mean(),
                K0_median=x.K0.median(),Kx0_median=x.Ex0.median(),Kx0_p10=x.Ex0.quantile(.1),
                Kx0_p90=x.Ex0.quantile(.9),K1_eV=x.K1.mean(),W_eV=x.W.mean(),
                W_pos_per_event=x.W.clip(lower=0).mean(),W_neg_per_event=x.W.clip(upper=0).mean(),
                dKcol_parent_eV=x.C.mean(),dK_eV=x.dK.mean(),dK_median=x.dK.median(),
                dK_p10=x.dK.quantile(.1),dK_p90=x.dK.quantile(.9),gain_fraction=x.dK.gt(0).mean(),
                positive_W_fraction=x.W.gt(0).mean(),tau_median=x.tau_RF.median(),
                start_phase_R=abs(np.exp(2j*np.pi*x.start_phase).mean()),
                end_phase_R=abs(np.exp(2j*np.pi*x.end_phase).mean()),
                zero_collision_fraction=x.Ncol.eq(0).mean(),inelastic_fraction=x.inelastic.mean())

def run_stats(r, mask, touches):
    second = mask & mask.shift(fill_value=False) & touches
    first_pair = second & ~second.shift(fill_value=False).where(touches,False)
    return first_pair,second

def bootstrap_by_uid(x, rng):
    """Resample tracked UIDs, keeping all their signed works paired."""
    sums=x.groupby("uid").W.agg(["sum","size"]).to_numpy()
    if len(sums)<2:
        return {}
    pick=rng.integers(len(sums),size=(4000,len(sums)))
    terms=sums[pick].sum(axis=1)
    work=terms[:,0]/terms[:,1]
    return dict(uid_boot_q025=np.quantile(work,.025),uid_boot_q975=np.quantile(work,.975))

def first_departure(gap,e,r,wall,rows,detail):
    upper=e[e.side==1].sort_values(["uid","exit_t_s"]).copy()
    upper["k"]=upper.groupby("uid").cumcount()
    upper["next_exit"]=upper.groupby("uid").exit_t_s.shift(-1)
    upper["hit_wall"]=upper.uid.map(wall)
    assert (upper.hit_wall.dropna()>=upper.loc[upper.hit_wall.notna(),"exit_t_s"]).all()
    upper=upper.merge(r[["uid","start_t_s","end_t_s","Ncol","W","C","dK","inelastic"]],
                      left_on=["uid","exit_t_s"],right_on=["uid","start_t_s"],how="left",validate="one_to_one")
    completed=upper.end_t_s.notna()
    assert np.allclose(upper.loc[completed,"next_exit"],upper.loc[completed,"end_t_s"],rtol=0,atol=1e-12)
    # Count uninterrupted returns from each UID's first observed powered-side exit.
    immediate_break=(~completed).groupby(upper.uid).cumsum()-(~completed).astype(int)
    u=upper.loc[immediate_break==0].copy()
    u["K"]=u.exit_K_staggered_eV
    u["K0"]=u.groupby("uid").K.transform("first")
    u["Kx0"]=u.groupby("uid").exit_Ex_staggered_eV.transform("first")
    u["step_W"]=u.groupby("uid").W.shift()
    u["step_C"]=u.groupby("uid").C.shift()
    u["step_dK"]=u.groupby("uid").dK.shift()
    u["cum_W"]=u.step_W.fillna(0).groupby(u.uid).cumsum()
    u["cum_C"]=u.step_C.fillna(0).groupby(u.uid).cumsum()
    u["cum_dK"]=u.K-u.K0
    assert (u.cum_dK-u.cum_W-u.cum_C).abs().max()<1.e-6
    terminal=u[u.end_t_s.isna()].copy()
    terminal["outcome"]=np.select([terminal.next_exit.notna(),terminal.hit_wall.notna()],
                                   ["chain_break","wall"],default="window_end")
    assert len(terminal)==u.uid.nunique() and terminal.uid.is_unique
    bands=[0,2,4,6,8,12,16,24,np.inf]
    for axis in ("K0","Kx0"):
        u["bin"]=pd.cut(u[axis],bins=bands,right=False,labels=False)
        terminal["bin"]=pd.cut(terminal[axis],bins=bands,right=False,labels=False)
        groups=list(range(len(bands)-1))
        if axis=="K0":groups.insert(0,-1)
        for i in groups:
            sub=u if i<0 else u[u.bin==i]
            ends=terminal if i<0 else terminal[terminal.bin==i]
            m=len(ends)
            if not m:continue
            for k in [0,1,2,3,4,5,6,8,10]:
                y=sub[sub.k==k]
                lost=ends.loc[ends.k<k,"outcome"].value_counts()
                assert len(y)+lost.sum()==m and y.uid.nunique()==len(y)
                rows.append(dict(gap_mm=gap,axis="all" if i<0 else axis,low_eV=0 if i<0 else bands[i],
                    high_eV=np.inf if i<0 else bands[i+1],k=k,N0=m,reached=len(y),fraction=len(y)/m,
                    chain_break=lost.get("chain_break",0),wall_lost=lost.get("wall",0),window_end=lost.get("window_end",0),
                    K_eV=y.K.mean(),K_median=y.K.median(),K_start_same_UID_eV=y.K0.mean(),
                    step_dK_eV=y.step_dK.mean(),step_W_eV=y.step_W.mean(),step_collision_eV=y.step_C.mean(),
                    cum_dK_eV=y.cum_dK.mean(),cum_W_eV=y.cum_W.mean(),cum_collision_eV=y.cum_C.mean(),
                    cum_dK_median=y.cum_dK.median(),cum_dK_p10=y.cum_dK.quantile(.1),cum_dK_p90=y.cum_dK.quantile(.9),
                    fraction_gained=y.cum_dK.gt(0).mean() if k>0 else np.nan))
    if gap in [45,50,55]:
        # Fixed set of UIDs observable through k=3. Same initial mix at each k.
        cohort=terminal.loc[terminal.k>=3,"uid"]
        for k in range(4):
            s=u[u.uid.isin(cohort)&u.k.eq(k)]
            assert len(s)==len(cohort)
            detail.append(dict(gap_mm=gap,k=k,N_same_UID=len(s),K_eV=s.K.mean(),K_median=s.K.median(),
                cum_dK_eV=s.cum_dK.mean(),cum_W_eV=s.cum_W.mean(),cum_C_eV=s.cum_C.mean(),
                gain_fraction=s.cum_dK.gt(0).mean() if k>0 else np.nan))

def review(root,out,gaps):
    out.mkdir(exist_ok=True,parents=True)
    files=json.loads((root/"files.json").read_text())
    old=pd.read_csv(root/"collisionfree_review/collisionfree_gap_summary.csv").set_index("gap_mm")
    gp=pd.read_csv(root/"comparison/data/gap_parameters.csv").set_index("gap_mm")
    gap_rows=[]; populations=[]; sensitivities=[]; phases=[]; counts=[]; matched=[]; traces=[]; qa=[]
    for gap in gaps:
        rng=np.random.default_rng(260000+gap)
        info,r,e,wall=read_tables(root,gap,files)
        orig=old.loc[gap]
        g=gp.loc[gap]
        assert info["first_RF"]==orig.RF_first and info["last_RF"]==orig.RF_last
        r=r.rename(columns={"W_field_eV":"W","dK_collision_parent_eV":"C","dK_staggered_eV":"dK"})
        upper=e[e.side==1].set_index(["uid","exit_t_s"])
        assert upper.index.is_unique and len(upper)==int(g.upper_encounters)
        start=upper.reindex(pd.MultiIndex.from_arrays([r.uid,r.start_t_s]))
        end=upper.reindex(pd.MultiIndex.from_arrays([r.uid,r.end_t_s]))
        r["K1"]=end.exit_K_staggered_eV.to_numpy()
        r["K0"]=r.K1-r.dK
        r["Ex0"]=start.exit_Ex_staggered_eV.to_numpy()
        r["Ncol"]=r.n_elastic+r.n_excitation+r.n_ionization
        r["inelastic"]=(r.n_excitation+r.n_ionization)>0
        error=(r.K0-start.exit_K_staggered_eV.to_numpy()).abs().max()
        residual=(r.dK-r.W-r.C).abs().max()
        assert r.K1.notna().all() and error<1e-7 and residual<1e-7
        near=r.near_fundamental.gt(0)
        free=r.Ncol.eq(0)
        touches=r.uid.eq(r.uid.shift()) & np.isclose(r.start_t_s,r.end_t_s.shift(),rtol=0,atol=1e-12)
        candidate=near&r.consecutive_returns.ge(2)
        strict=near&free
        first_pair,second=run_stats(r,strict,touches)
        first=first_pair.shift(-1,fill_value=False)
        assert int(near.sum())==orig.near_1T_returns and strict.sum()==orig.collisionfree_near_1T_returns
        assert int(first.sum())==orig.collisionfree_observed_runs_ge2 and second.sum()==orig.collisionfree_second_plus_returns
        assert int(candidate.sum())==g.candidate_returns and (candidate[second]).all()
        if second.any():
            assert abs(r.W[second].mean()-orig.strict_mean_signed_work_eV)<1e-7
        if candidate.any():
            assert abs(r.W[candidate].mean()-g.candidate_fieldwork_eV)<1e-7
        qa.append(dict(gap_mm=gap,first_RF=info["first_RF"],last_RF=info["last_RF"],upper_exits=len(upper),
                    upper_returns=len(r),endpoints_verified=int(r.K1.notna().sum()),unmatched_start=int(r.Ex0.isna().sum()),
                    max_abs_exit_error_eV=error,max_abs_ledger_error_eV=residual))
        row=dict(gap_mm=gap,background_passed=g.background_passed,returns=len(r),near=near.sum(),free=free.sum(),
                 near_free=strict.sum(),near_percent=100*near.mean(),free_among_near_pct=100*strict.sum()/near.sum(),
                 repeated_free_runs=first.sum(),strict_second_plus=second.sum(),
                 strict_per_100k=1e5*second.mean(),continuation_pct=100*second.sum()/strict.sum() if strict.any() else np.nan,
                 repeated_inclusive=candidate.sum(),inclusive_pct=100*candidate.mean(),
                 net_P_Wm2=orig.electron_net_field_power_Wm2,ne_m3=g.ne_volume_m3,Te_eV=g.Te_energy_equiv_eV,
                 ne_column_m2=g.ne_volume_m3*gap/1000,eV_electron_RF=g.electron_power_eV_per_particle_per_RF,
                 ionization_m3s=g.mean_ionization_m3s,ionization_column_m2s=g.mean_ionization_m3s*gap/1000,
                 strict_selected_Wm2=orig.strict_selected_work_power_Wm2_estimate,
                 variation40_eV=orig.strict_work_40RF_variation_eV,
                 W_pos_eV_per_event=r.W[second].clip(lower=0).mean(),W_neg_eV_per_event=r.W[second].clip(upper=0).mean(),
                 strict_W=r.W[second].mean(),strict_n_negative=r.W[second].lt(0).sum(),
                 Kx_first_median_eV=r.Ex0[first].median(),Kx_near_free_median_eV=r.Ex0[strict].median())
        row.update(bootstrap_by_uid(r[second],rng))
        gap_rows.append(row)
        masks={"all":near|~near,"near":near,"near_free":strict,"repeated_inclusive":candidate,
               "strict_first":first,"strict_second_plus":second,"strict_second_only":first_pair,
               "zero":free,"one":r.Ncol.eq(1),"two_plus":r.Ncol.ge(2),"elastic_only":~free&~r.inelastic,
               "inelastic":r.inelastic,"repeated_zero":candidate&free,"repeated_one":candidate&r.Ncol.eq(1),
               "repeated_two_plus":candidate&r.Ncol.ge(2),"repeated_elastic_only":candidate&~free&~r.inelastic,
               "repeated_inelastic":candidate&r.inelastic,"strict_gain":second&r.W.gt(0),"strict_loss":second&r.W.lt(0)}
        for key,mask in masks.items():
            populations.append(dict(gap_mm=gap,population=key,**summary(r[mask])))
        for order in (1,2,3):
            for width in (.05,.10,.15):
                within=near if order==1 and width==.1 else r.tau_RF.sub(order).abs().le(width)
                for scope,qualifies in (("all",within),("no_collision",within&free)):
                    pair,repeat=run_stats(r,qualifies,touches)
                    sensitivities.append(dict(gap_mm=gap,order=order,absolute_halfwidth_RF=width,scope=scope,
                        singles=int(qualifies.sum()),observed_runs_ge2=int(pair.sum()),second_plus=int(repeat.sum()),
                        second_per_100k=1e5*repeat.mean(),W_eV=r.W[repeat].mean(),dK_eV=r.dK[repeat].mean()))
        if gap in [45,50,55]:
            for key in ["near_free","strict_second_plus","repeated_inclusive","all"]:
                rs=r[masks[key]]
                for phase_type in ["start_phase","turn_end_phase"]:
                    for j in range(8):
                        q=rs[(rs[phase_type]>=j/8)&(rs[phase_type]<(j+1)/8)]
                        phases.append(dict(gap_mm=gap,population=key,phase=phase_type,lower=j/8,upper=(j+1)/8,
                                           count=len(q),positive_count=q.W.gt(0).sum(),W_eV=q.W.mean(),
                                           dK_eV=q.dK.mean(),total_W_eV=q.W.sum()))
        for n,mask in [(1,first),(2,first_pair)]:
            for x in r[mask].itertuples():
                traces.append(dict(gap_mm=gap,k=n,uid=x.uid,start_s=x.start_t_s,K0=x.K0,Kx0=x.Ex0,K1=x.K1,
                                   phase_start=x.start_phase,phase_turn_end=x.turn_end_phase,tau_RF=x.tau_RF,W_eV=x.W))
        first_departure(gap,e,r,wall,counts,matched)
        print(gap,len(r),int(first.sum()),len(upper),flush=True)
    for name,table in [("gap",gap_rows),("return_groups",populations),("thresholds",sensitivities),("phase",phases),
                       ("first_exit",counts),("matched_k3",matched),("strict_pairs",traces),("checks",qa)]:
        pd.DataFrame(table).sort_values("gap_mm",kind="stable").to_csv(out/(name+".csv"),index=False,float_format="%.11g")
if __name__=="__main__":
    review(Path(sys.argv[1]),Path(sys.argv[2]),[int(t) for t in sys.argv[3:]] or list(range(30,81,5)))
