from figures import *
def sparse():
    fig=page('무충돌 연속 왕복의 반사 시점과 에너지','각 조건에서 가장 길게 이어진 구간    ·    동률이면 최초 기록')
    for x,t in [(.075,'1356_50'),(.55,'60_14')]:
        w=.397;m=info(t);s=load(t,'AllRuns').iloc[0];e=load(t,'StrictContacts');e=e.loc[e.run==s.run]
        r=load(t,'Strict');r=r.loc[r.run==s.run]
        tx(fig,x,.819,f"{m['freq_MHz']} MHz    /    {m['gap']} mm    ·    UID {int(s.uid)}",12,ink,True)
        tx(fig,x+w,.819,f'{int(s.n_returns)}회 연속',10,teal,True,'right')
        tx(fig,x,.773,'왕복 시간 (RF)     '+'    /    '.join('%.3f'%k for k in r.tau_RF),9,dim)
        a=fig.add_axes([x,.624,w,.085]);b=fig.add_axes([x,.408,w,.150]);c=fig.add_axes([x,.177,w,.163])
        for ax in [a,b,c]:
            ax.set_xlim(-.28,e.exit_rel_RF.max()+.25)
            ax.xaxis.set_major_locator(ticker.MultipleLocator(1))
            ax.grid(axis='y',color=grey,lw=.65)
            ax.set_axisbelow(True)
            for v in e[e.side.eq(1)].exit_rel_RF:ax.axvline(v,lw=.75,c='#B5C6CA',ls='--',zorder=0)
            if ax!=c:ax.tick_params(labelbottom=False,length=0)
        a.set_ylim(-.5,1.5);a.set_yticks([0,1],['하부','상부']);a.spines['left'].set_visible(False);a.spines['bottom'].set_visible(False)
        a.text(0,1.09,'(a)  전기장에 의한 반사 시점',transform=a.transAxes,fontsize=9,color=dim,weight='bold')
        b.text(0,1.06,'(b)  반사 시 해당 전극의 쉬스 팽창 속도    ·    밀도비 기준',transform=b.transAxes,fontsize=9,color=dim,weight='bold')
        b.axhline(0,c=dim,lw=.8)
        b.set_ylabel('u  (10⁵ m/s)')
        u=e.N80_u_turn_ms/1e5;maxu=max(np.max(abs(u)),.01);b.set_ylim(-maxu*1.25,maxu*1.25);draw(b)
        c.text(0,1.06,'(c)  기준면 출구에서의 총 운동에너지',transform=c.transAxes,fontsize=9,color=dim,weight='bold')
        c.set_ylabel('K  (eV)');c.set_xlabel('첫 상부 출구 기준  t / T'+r'$_{\mathrm{RF}}$')
        c.set_ylim(e.exit_K_staggered_eV.min()*.87,e.exit_K_staggered_eV.max()*1.16);draw(c)
        for side,col,mk in [(1,teal,'o'),(0,clay,'s')]:
            grp=e[e.side==side]
            a.scatter(grp.turn_rel_RF,grp.side,s=38,c=col,marker=mk,zorder=4)
            b.vlines(grp.turn_rel_RF,0,grp.N80_u_turn_ms/1e5,lw=1.7,color=col)
            b.scatter(grp.turn_rel_RF,grp.N80_u_turn_ms/1e5,s=25,c=col,marker=mk,zorder=4)
            c.scatter(grp.exit_rel_RF,grp.exit_K_staggered_eV,s=33,c=col,marker=mk,zorder=4)
            if side:
                for _,row in grp.iterrows():
                    c.annotate(f'{row.exit_K_staggered_eV:.2f}',(row.exit_rel_RF,row.exit_K_staggered_eV),xytext=(0,8),textcoords='offset points',fontsize=8.2,color=ink,ha='center')
        tx(fig,x,.087,f'상부 출구    {s.K_start_eV:.3f} → {s.K_end_eV:.3f} eV     ·     ΔK = {s.sum_W_eV:+.3f} eV',10,ink,True)
    hline(fig,.062)
    tx(fig,.034,.035,'●  상부  0.75 L',9,teal,True)
    tx(fig,.143,.035,'■  하부  0.25 L',9,clay,True)
    tx(fig,.966,.035,'점선은 상부 출구 시각입니다. 반사 시점과 출구 시각이 다르며, 저장되지 않은 중간 궤적은 연결하지 않았습니다.',8.7,dim,False,'right')
    return fig
def distribution():
    fig=page('무충돌 연속 왕복 구간의 에너지 변화','상부 출구 기준    ·    0.90–1.10 RF 왕복이 2회 이상 이어진 구간')
    tags=['1356_50','60_14','60_15']
    arr=[load(t,'AllRuns').sum_W_eV.to_numpy() for t in tags]
    maxval=np.ceil(max(np.max(np.abs(x)) for x in arr))
    for t,y,d in zip(tags,[.615,.39,.165],arr):
        m=info(t);ax=fig.add_axes([.34,y,.59,.154])
        tx(fig,.048,y+.137,f"{m['freq_MHz']} MHz   /   {m['gap']} mm",12,ink,True)
        tx(fig,.048,y+.098,f"{m['count']:,} RF    ·    {len(d):,}구간    ·    증가 {sum(d>0):,}구간 ({100*(d>0).mean():.1f}%)",9,dim)
        tx(fig,.048,y+.058,f"평균  {d.mean():+.3f} eV       중앙값  {np.median(d):+.3f} eV",9.5,teal,True)
        tx(fig,.048,y+.019,f"중앙 50%    {np.percentile(d,25):+.2f} ~ {np.percentile(d,75):+.2f} eV",9,dim)
        v,edges=np.histogram(d,bins=np.arange(-maxval,maxval+.25,.5))
        centers=(edges[1:]+edges[:-1])/2
        ax.bar(centers,100*v/len(d),width=.45,color=np.where(centers<0,blue,teal))
        ax.set_ylabel('구간 비율  (%)');ax.set_xlim(-maxval,maxval)
        ax.axvline(0,c=ink,lw=.9)
        ax.yaxis.set_major_locator(ticker.MaxNLocator(nbins=4))
        ax.axvline(d.mean(),c=clay,ls='--',lw=1.55)
        ax.grid(axis='y',lw=.55,color=grey);ax.set_axisbelow(True)
        ax.xaxis.set_major_locator(ticker.MultipleLocator(2))
    ax.set_xlabel('전체 구간의 운동에너지 변화   ΔK  (eV)')
    tx(fig,.34,.823,'감소',9,blue,True);tx(fig,.399,.823,'증가',9,teal,True);tx(fig,.458,.823,'주황 점선  평균',9,clay,True);tx(fig,.929,.823,'구간 폭 0.5 eV    ·    세로축은 조건별로 다름',9,dim,False,'right')
    hline(fig,.06)
    tx(fig,.035,.033,'한 구간을 한 번씩 집계했습니다. 같은 전자도 분리된 구간에 다시 포함될 수 있습니다. 전자 분율 및 방전 전체 가열량과 구분해 해석하세요.',9,dim)
    return fig
if __name__=='__main__':
    for n,fn in [('strict',sparse),('distribution',distribution)]:
        fig=fn();fig.savefig(n+'.png',dpi=100);plt.close(fig)
