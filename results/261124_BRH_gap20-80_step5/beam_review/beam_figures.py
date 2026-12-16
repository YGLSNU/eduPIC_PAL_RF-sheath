"""Render study plots. Use a Korean-capable font such as Noto Sans CJK KR."""
from pathlib import Path
import os,sys
os.environ.setdefault("MPLCONFIGDIR","/tmp/edupic-beam-plots")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,TwoSlopeNorm
from matplotlib import font_manager
fonts=[x.name for x in font_manager.fontManager.ttflist]
font=next((f for f in ("Noto Sans CJK KR","Noto Sans CJK JP","NanumGothic","Malgun Gothic","AppleGothic") if f in fonts),"sans-serif")
plt.rcParams.update({"font.family":font,"font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,
    "axes.unicode_minus":False,"axes.edgecolor":"#9badb5","axes.labelcolor":"#263e4d",
    "axes.titlecolor":"#123746","axes.titleweight":"bold","axes.titlepad":10,
    "xtick.color":"#354e5c","ytick.color":"#354e5c","figure.facecolor":"white"})
teal,navy,orange,blue,gray="#007a70","#173f56","#c3541b","#3371a5","#708799"
def setup(ax):
    ax.set_axisbelow(True)
    ax.grid(axis="y",color="#dde6e8",lw=.7)
    ax.tick_params(length=3)
def save(fig,output):
    fig.savefig(output,dpi=190,bbox_inches="tight",pad_inches=.1)
    plt.close(fig)
def gap_figure(d,out):
    g=pd.read_csv(d/"gap.csv")
    x=g.gap_mm.to_numpy()
    fig,a=plt.subplots(2,2,figsize=(10.5,6.25),layout="constrained")
    for ax in a.flat:
        setup(ax)
        ax.set_xticks(np.arange(30,81,10))
        ax.axvspan(47.7,52.3,color="#e7f3ef",zorder=0)
        ax.set_xlim(27,83)
        ax.set_xlabel("전극 간격 (mm)")
    y=g.repeated_free_runs
    a[0,0].bar(x,y,width=3.4,color=[orange if t==50 else teal for t in x])
    for t,n in zip(x,y):
        a[0,0].annotate(str(n),(t,n),ha="center",xytext=(0,3),textcoords="offset points",fontsize=9)
    a[0,0].set(title="무충돌 1 RF 연속 왕복",ylabel="구간 수 / 1,000 RF",ylim=(0,74))
    a[0,1].plot(x,g.net_P_Wm2,"o-",c=navy,lw=1.8,ms=5)
    a[0,1].scatter([45,50],g.net_P_Wm2[g.gap_mm.isin([45,50])],s=48,c=orange,zorder=4)
    a[0,1].annotate("45 mm   27.620\n50 mm   27.586",(47,27.6),(52,19),fontsize=9.5,color=navy,
                    arrowprops=dict(arrowstyle="-",color=gray))
    a[0,1].set(title="전체 전자의 전기장 일",ylabel="순전력 (W/m²)",ylim=(12,30))
    a[1,0].plot(x,g.ne_column_m2/1.e13,"o-",color=blue,lw=1.8,ms=5)
    a[1,0].set(title="단위 면적당 전자 수",ylabel="전자 수 (10¹³ / m²)")
    a[1,1].plot(x,g.eV_electron_RF,"o-",color=teal,lw=1.8,ms=5)
    a[1,1].set(title="전자 한 개당 한 주기의 전기장 일",ylabel="eV / 전자 / RF",yscale="log")
    a[1,1].set_yticks([.07,.1,.2,.4,.8],["0.07","0.10","0.20","0.40","0.80"])
    save(fig,out/"gap.png")
def phase_figure(d,out):
    rows=pd.read_csv(d/"reflection_work.csv")
    x=rows[(rows.gap_mm==50)&(rows.selection=="strict_second_plus")]
    edge=pd.read_csv(d/"sheath_proxy.csv")
    edge=edge[(edge.gap_mm==50)&(edge.ratio==.8)]
    fig,axs=plt.subplots(2,1,figsize=(9.4,5.9),height_ratios=[.85,1.7],sharex=True,layout="constrained")
    for ax in axs:
        setup(ax)
        ax.axvspan(.375,.5,color="#f9e8dd",lw=0)
        ax.axvspan(.5,.625,color="#e6f3f1",lw=0)
        ax.axvline(.5,color=gray,lw=.85,ls="--")
    axs[0].plot(edge.phase,edge.width_mm,c=navy,lw=2)
    axs[0].set(ylabel="상부 쉬스 두께 (mm)",title="50 mm  |  상부 쉬스의 위상 평균 경계와 무충돌 반복 왕복의 일")
    axs[1].axhline(0,c=gray,lw=.9)
    axs[1].scatter(x.turn_end_phase,x.Wtotal_eV,s=32,color=np.where(x.Wtotal_eV>0,orange,teal),edgecolors="white",alpha=.9,lw=.5)
    for a,b in [(.375,.5),(.5,.625)]:
        sample=x[x.turn_end_phase.between(a,b,inclusive="left")]
        avg=sample.Wtotal_eV.mean()
        axs[1].plot([a,b],[avg,avg],c=navy,lw=2.1)
        axs[1].text((a+b)/2,.955,f"{avg:+.3f} eV\n{len(sample)}회",ha="center",va="top",color=navy,
                    transform=axs[1].get_xaxis_transform(),fontsize=9.6)
    axs[1].set_xlabel("상부 전극 RF 위상 t/T   (아래 점은 왕복이 끝날 때의 상부 반사 위상)")
    axs[1].set(ylabel="왕복당 전기장 일 (eV)",xlim=(.20,.78))
    axs[1].set_ylim(x.Wtotal_eV.min()-.35,x.Wtotal_eV.max()+.95)
    axs[1].set_xticks([.25,.375,.5,.625,.75],["0.25","0.375","0.50","0.625","0.75"])
    save(fig,out/"phase.png")
def heatmaps(d,out):
    data=pd.read_csv(d/"first_exit.csv")
    a=data[(data.gap_mm==50)&(data.axis=="K0")&data.k.between(1,5)&(data.low_eV<24)]
    mat=lambda value:a.pivot(index="low_eV",columns="k",values=value).to_numpy()
    n=mat("reached")
    ini=mat("N0")[:,0]
    names=["0–2","2–4","4–6","6–8","8–12","12–16","16–24"]
    fig,axs=plt.subplots(1,2,figsize=(10.6,5.2),layout="constrained")
    pos=LinearSegmentedColormap.from_list("prob",["#f5f9fa","#70bcb6","#025b59"])
    signed=LinearSegmentedColormap.from_list("delta",["#135d84","#c1d9ea","#f8f8f5","#fbc89e","#ad4516"])
    for j,(ax,v,c,title) in enumerate(zip(axs,[mat("fraction")*100,mat("cum_dK_eV")],[pos,signed],
                                    ["도달한 전자 / 초기 전자 (%)","도달 전자의 누적 ΔK (eV)"])):
        norm=TwoSlopeNorm(vmin=-13,vcenter=0,vmax=6) if j else plt.Normalize(0,57)
        ax.imshow(v,aspect="auto",cmap=c,norm=norm)
        for row,col in np.ndindex(v.shape):
            number=f"{v[row,col]:+.2f}" if j else f"{v[row,col]:.1f}%"
            color="white" if norm(v[row,col])>(.81 if j else .67) or (j and norm(v[row,col])<.16) else navy
            ax.text(col,row-.12,number,ha="center",va="center",fontsize=9.7,color=color)
            ax.text(col,row+.19,"n="+str(int(n[row,col])),ha="center",va="center",fontsize=7.7,color=color)
        ax.set_title(title)
        ax.set_xticks(range(5),range(1,6))
        ax.set_xlabel("연속 왕복 순번 k")
        ax.set_yticks(range(len(names)),[f"{b}  ({int(u):,})" for b,u in zip(names,ini)] if j==0 else names)
        ax.set_xticks(np.arange(0.5,4.7),minor=True);ax.set_yticks(np.arange(.5,6.7),minor=True)
        ax.grid(which="minor",color="white",lw=1.25)
        ax.tick_params(which="both",length=0)
        for spine in ax.spines.values():spine.set_visible(False)
    axs[0].set_ylabel("초기 출사 K (eV)  ·  괄호 안은 초기 전자 수")
    save(fig,out/"beam.png")
def matched_figure(d,out):
    data=pd.read_csv(d/"matched_k3.csv")
    fig,axes=plt.subplots(1,2,figsize=(10.2,3.6),layout="constrained")
    for ax in axes:setup(ax)
    for gap,c in zip([45,50,55],[blue,teal,orange]):
        a=data[data.gap_mm==gap]
        axes[0].plot(a.k,a.K_eV,marker="o",lw=1.8,c=c,label=f"{gap} mm  (n={int(a.N_same_UID.iloc[0]):,})")
    axes[0].set(xticks=range(4),title="세 번 도달한 동일 전자 추적",xlabel="왕복 순번 k",ylabel="평균 운동에너지 (eV)",ylim=(3.6,8))
    axes[0].legend(frameon=False,fontsize=8.6,loc="lower right")
    x=np.arange(3)
    a=data[data.k==3]
    axes[1].bar(x-.24,a.cum_W_eV,width=.24,label="전기장 일",color=orange)
    axes[1].bar(x,a.cum_C_eV,width=.24,label="충돌 변화",color=blue)
    axes[1].bar(x+.24,a.cum_dK_eV,width=.24,label="순변화",color=teal)
    axes[1].axhline(0,c=navy,lw=.75)
    axes[1].set_xticks(x,["45","50","55"])
    axes[1].set(title="세 왕복 동안의 누적 에너지 변화",xlabel="전극 간격 (mm)",ylabel="전자당 에너지 (eV)",ylim=(-5.8,10.8))
    axes[1].legend(ncol=3,loc="upper center",frameon=False,fontsize=8.4,handlelength=1.1)
    save(fig,out/"matched.png")
if __name__=="__main__":
    data=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    for draw in (gap_figure,phase_figure,heatmaps,matched_figure):draw(data,out)
