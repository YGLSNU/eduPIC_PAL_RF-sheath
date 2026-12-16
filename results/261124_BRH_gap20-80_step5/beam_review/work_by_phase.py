"""After beam_review.py and reflection_review.py, run python work_by_phase.py output_dir."""
from pathlib import Path
import sys
import pandas as pd
import numpy as np

def calculate(folder):
    p=pd.read_csv(folder/"strict_pairs.csv")
    x=pd.read_csv(folder/"reflection_work.csv").query("selection=='strict_second_plus'").copy()
    rows=[]
    for g in [45,50,55]:
        group=p[p.gap_mm.eq(g)].copy()
        group["run"]=group.groupby(["uid","k"]).cumcount()
        pair=group.pivot(index=["uid","run"],columns="k",values=["K0","K1","W_eV"])
        assert np.allclose(pair.K1[1],pair.K0[2])
        first,second=pair.W_eV[1],pair.W_eV[2]
        signed=first+second
        uid=signed.groupby(level=0).agg(["sum","size"]).to_numpy()
        rng=np.random.default_rng(13100+g)
        samples=uid[rng.integers(len(uid),size=(10000,len(uid)))].sum(axis=1)
        lo,hi=np.quantile(samples[:,0]/samples[:,1],[.025,.975])
        rows.append(dict(gap_mm=g,pairs=len(pair),uids=len(uid),K0_eV=pair.K0[1].mean(),K1_eV=pair.K1[1].mean(),
            K2_eV=pair.K1[2].mean(),first_W_eV=first.mean(),second_W_eV=second.mean(),sum_eV=signed.mean(),
            both_gained=((first>0)&(second>0)).sum(),both_lost=((first<0)&(second<0)).sum(),
            switched_sign=(first*second<0).sum(),net_gain=(signed>0).sum(),two_return_q025=lo,two_return_q975=hi))
    pd.DataFrame(rows).to_csv(folder/"pair_balance.csv",index=False,float_format="%.11g")
    rows=[]
    for g,z in x.groupby("gap_mm"):
        for name,q in [("all",z),("0.375_to_0.5",z.query("0.375<=turn_end_phase<0.50")),("0.5_to_0.625",z.query("0.5<=turn_end_phase<0.625"))]:
            rows.append(dict(gap_mm=g,turn_phase=name,n=len(q),positive=(q.Wtotal_eV>0).sum(),uids=q.uid.nunique(),
              **{c:q[c].mean() for c in ["Wtop_eV","Wground_eV","Wother_eV","Wtotal_eV"]}))
    pd.DataFrame(rows).to_csv(folder/"phase_balance.csv",index=False,float_format="%.11g")
if __name__=="__main__":calculate(Path(sys.argv[1]))
