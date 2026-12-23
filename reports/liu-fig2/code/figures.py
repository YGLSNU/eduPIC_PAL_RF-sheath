from tables import *
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt, colors, ticker, patheffects as pe
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle, Patch
from matplotlib.colors import LinearSegmentedColormap
for font in Path('font').glob('RFNotoKR-*.ttf'):mpl.font_manager.fontManager.addfont(str(font))
mpl.rcParams.update({'font.family':['RF Noto KR','DejaVu Sans'],'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'axes.unicode_minus':True,'axes.linewidth':.65,'axes.edgecolor':'#B5C6CA','xtick.color':'#364F61','ytick.color':'#364F61','axes.labelcolor':'#223E4B','xtick.major.size':3,'ytick.major.size':3,'mathtext.fontset':'dejavusans','axes.titlelocation':'left'})
ink='#102F40'; dim='#496575';grey='#DCE5E8';teal='#007872';blue='#1C548A';clay='#BD451D';violet='#951670';jade='#D1F3DF';dark='#0D1D29';paper='#FFFFFF'
CM=LinearSegmentedColormap.from_list('Fluence',['#F6FAFC','#CFE6F1','#60BAC8','#28A696','#B0D060','#FFE986','#F79043','#CB452C','#8C2344'],256)
def tx(fig,x,y,s,fs=10,c=ink,bold=False,align='left',**kw):
    return fig.text(x,y,s,fontsize=fs,color=c,weight='bold' if bold else 'normal',va='center',ha=align,**kw)
def hline(fig,y):
    fig.add_artist(Line2D([.032,.967],[y,y],transform=fig.transFigure,color=grey,lw=.85))
def page(title,right):
    fig=plt.figure(figsize=(13.35,8.30),facecolor=paper)
    tx(fig,.034,.960,'eduPIC    /    BRH      +      Liu et al. (2011)   ·   Fig. 2',9,teal,True)
    tx(fig,.034,.910,title,18,ink,True)
    tx(fig,.966,.956,'Ar    ·    20 mTorr    ·    350 K    ·    250 V peak',9.5,dim,False,'right')
    tx(fig,.966,.911,right,10,dim,False,'right')
    hline(fig,.868)
    return fig
def profile(ax,L=4):
    ax.set_xlim(0,L); ax.xaxis.set_major_locator(ticker.MultipleLocator(.5))
    ax.xaxis.set_major_formatter(ticker.FormatStrFormatter('%g'))
    ax.grid(True,axis='y',color=grey,lw=.5)
    ax.set_axisbelow(True)
    for v in np.arange(1,L):ax.axvline(v,lw=.65,c='#A8BDC5',ls=':',zorder=0)
def edgekey(met):
    return '|〈E〉| = 100 V/m' if met=='E100' else '〈nₑ〉 / 〈nᵢ〉 = 0.8'
def getmax(v):
    for k in [1.5,2,2.5,3,4,5,6,8,10,12,15,20,25,30,40,50,60,80,100,120,150,200]:
        if k>v:return k
    return v
def mat(ax,fig,x,y,w,h,m,ph,met,cx=None,labels=True):
    gap=m['gap']*.1
    I=np.load(mp(m['tag'])/'native.npz')['I']/1e20
    scale=getmax(I.max())
    step=gap/(len(I)-1)
    # Pixel centers are native mesh points and RF bin centers. Only the infinitesimal sliver before the first cell repeats.
    a=.5/m['nsteps']
    phase=np.tile(I,(1,4))
    image=ax.imshow(np.c_[phase[:,-1],phase],extent=[a-1/200,4+a,-step/2,gap+step/2],origin='lower',aspect='auto',vmin=0,vmax=scale,cmap=CM,interpolation='nearest',rasterized=True)
    ax.set_ylim(0,gap);ax.set_xlim(0,4)
    ax.yaxis.set_major_locator(ticker.MaxNLocator(5,steps=[1,2,2.5,5,10],prune='upper'))
    for i in [1,2,3]:ax.axvline(i,c='#52697C',lw=.6,alpha=.42,ls=':')
    ax.tick_params(labelbottom=False)
    if labels:ax.set_ylabel('위치  x  (cm)')
    if met:
        for side in ['ground','powered']:
            xx=ph['t_RF'].to_numpy();yy=.1*ph[met+'_x_'+side+'_mm'].to_numpy()
            ln,=ax.plot(np.r_[xx[-1]-4,xx,xx[0]+4],np.r_[yy[-1],yy,yy[0]],c=violet,ls=(0,(4,2)),lw=1.3)
            ln.set_path_effects([pe.Stroke(linewidth=2.3,foreground='#FFFEF9',alpha=.91),pe.Normal()])
    cbar=fig.add_axes([cx or x+w+.008,y,.009,h])
    cb=fig.colorbar(image,cax=cbar,ticks=np.linspace(0,scale,5))
    cb.outline.set_visible(False);cb.ax.tick_params(labelsize=8,length=2,pad=2)
    cb.ax.yaxis.set_major_formatter(ticker.FormatStrFormatter('%g'))
    return image
def draw(ax):
    ax.yaxis.set_major_locator(ticker.MaxNLocator(nbins=4,steps=[1,2,2.5,5,10]))
def panel(fig,x,tag,met,header='',alt=False):
    W=.379;y=.53;H=.225
    m=info(tag);k='Alt' if alt else ''
    ph=load(tag,'Sheath4T');q=load(tag,'Track'+k);ev=load(tag,'Turns'+k);r=load(tag,'Returns'+k)
    uid=q.uid.iloc[0]
    main=f"{m['freq_MHz']} MHz    /    {m['gap']} mm"
    tx(fig,x,.832,header or main,12,ink,True)
    tx(fig,x+W,.832,f'UID {uid}',9,teal,True,'right')
    tx(fig,x,.798,f"배경  {m['count']:,} RF 평균     ·     전자 궤적  RF {m['track_RF1']}–{m['track_RF4']}     ·     1 RF = {1000/m['freq_MHz']:.2f} ns",8.5,dim)
    a=fig.add_axes([x,y,W,H]);mat(a,fig,x,y,W,H,m,ph,met)
    line,=a.plot(q.t_RF,q.x_cm,lw=1.25,c=dark,zorder=6)
    line.set_path_effects([pe.Stroke(linewidth=2.85,foreground='#FFFFFF',alpha=.96),pe.Normal()])
    a.scatter(q.t_RF[::16],q.x_cm[::16],c=dark,s=5,linewidths=0,zorder=7)
    a.scatter(ev.turn_RF,ev.x_track_interp_mm/10,c='white',edgecolors=dark,s=18,lw=1.0,zorder=8)
    a.text(0,.996,'(a)  이온화율   [10²⁰ m⁻³ s⁻¹]    ·    쉬스 경계와 전자 위치',size=8.6,weight='bold',color=dim,transform=a.transAxes,va='bottom')
    b=fig.add_axes([x,.354,W,.128]);profile(b)
    u=ph[met+'_u_powered_ms']/1e6
    b.plot(ph.t_RF,u,c=blue,lw=1.05)
    b.axhline(0,c='#496575',lw=.65,zorder=1)
    b.set_ylim(min(0,u.min())*1.09,max(0,u.max())*1.09);draw(b)
    b.set_ylabel('u  (10⁶ m/s)');b.tick_params(labelbottom=False)
    b.text(0,1.024,'(b)  상부 쉬스 팽창 속도    ·    양수는 팽창',size=8.6,weight='bold',color=dim,transform=b.transAxes)
    c=fig.add_axes([x,.176,W,.130]);profile(c)
    c.plot(q.t_K_RF,q.K_eV,c=clay,lw=1.2)
    c.set_ylabel('K  (eV)');c.set_ylim(0,q.K_eV.max()*1.1);draw(c)
    c.text(0,1.025,'(c)  같은 전자의 총 운동에너지',size=8.6,weight='bold',color=dim,transform=c.transAxes)
    c.set_xlabel('경과 시간  t / T'+r'$_{\mathrm{RF}}$')
    strict=r[(r.strict==1)&(r.side==1)]
    for _,row in strict.iterrows():
        for ax in (b,c):
            ax.axvspan(row.start_RF,row.end_RF,fc=jade,ec=None,alpha=.75,zorder=-1)
            for x1 in [row.start_RF,row.end_RF]:ax.axvline(x1,c='#459876',alpha=.8,lw=.75,ls='--',zorder=1)
    if len(strict):
        t=f"표시된 무충돌 왕복  {len(strict)}회    ·    ΔK = {strict.dK_staggered_eV.sum():+.3f} eV"
        if tag=='60_15' and not alt:t='연속 2회 중 첫 왕복만 표시    ·    ΔK = +0.705 eV'
    elif tag=='1356_50':t='0.996 RF 왕복 중 탄성충돌 12회    ·    무충돌 연속 조건 미해당'
    elif alt:t='충돌 포함 예시    ·    연속 무충돌 구간 미해당'
    else:t='표시한 전자의 4주기 안에서 무충돌 연속 왕복 구간 미확인'
    tx(fig,x,.087,t,9,teal if len(strict) else dim,True)
    return len(strict)
def compare(lft,rgt,method1,method2,alt=False):
    m=info(lft);single=lft==rgt
    title=(f"{m['freq_MHz']} MHz    /    {m['gap']} mm    ·    쉬스 경계 정의 비교" if single else '주파수별 4주기 전자 궤적과 쉬스 운동')
    if alt:title='60 MHz    /    15 mm    ·    추가 전자 궤적'
    right='전기장 경계와 밀도비 경계를 같은 전자에 적용' if single else ('Liu 그림의 전기장 기준     '+edgekey(method1) if method1=='E100' else '밀도비 비교 기준     '+edgekey(method1))
    fig=page(title,right)
    s=panel(fig,.074,lft,method1,'전기장    '+edgekey(method1) if single else '',alt)
    s+=panel(fig,.560,rgt,method2,'밀도비    '+edgekey(method2) if single else '',alt)
    hline(fig,.062)
    tx(fig,.034,.035,'검은 선  전자 궤적     ○  반사 시점     자주색 점선  쉬스 경계'+('     연두색  연속 구간에 속한 완전한 왕복' if s else ''),8.4,dim)
    tx(fig,.966,.035,'상부 RF / 하부 접지    ·    배경은 위상평균을 4회 반복    ·    중앙차분 속도',8.4,dim,False,'right')
    return fig
def main():
    tests=[('comparison','1356_50','60_14','E100','E100'),('density','1356_50','60_14','N80','N80')]
    if len(sys.argv)>1 and sys.argv[1]=='preview':
        for n,t,r,a,b in tests:
            fig=compare(t,r,a,b);fig.savefig(n+'.png',dpi=115);plt.close(fig)
        return
    import extras,paper
    with PdfPages(ROOT/'Liu_Fig2_eduPIC.pdf',metadata={'Title':'eduPIC • BRH • Liu Fig. 2','Author':'eduPIC analysis'}) as pdf:
        def save(fig,n):
            fig.savefig(FIG/(n+'.png'),dpi=155)
            pdf.savefig(fig,dpi=155);plt.close(fig);print(n,flush=True)
        for n,t,r,a,b in tests:save(compare(t,r,a,b),n)
        save(extras.sparse(),'strict')
        save(extras.distribution(),'distribution')
        save(paper.motion(),'motion')
        save(paper.guide(),'guide')
        for m in cases():save(compare(m['tag'],m['tag'],'E100','N80'),name(m))
        save(compare('60_15','60_15','E100','N80',True),'60MHz_15mm_alt')
if __name__=='__main__':main()
