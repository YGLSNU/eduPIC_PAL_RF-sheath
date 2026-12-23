"""Generate native phase maps and ready-to-paste numerical tables."""
from extract import *
import xlsxwriter
from zipfile import ZipFile, ZIP_DEFLATED
ROOT=Path('publish')
XL=ROOT/'Excel'
CSV=Path('CSV')
FIG=ROOT/'figures'
for d in [ROOT,XL,CSV,FIG]:d.mkdir(exist_ok=True,parents=True)
def name(m):return ('13p56' if m['freq_MHz']==13.56 else '60')+'MHz_'+str(m['gap'])+'mm'
def mp(tag):return Path('cache')/tag
def load(tag,k):return pd.read_pickle(mp(tag)/'tables'/(k+'.pkl'))
def info(tag):return readj(mp(tag)/'summary.json')
def cases():return [readj(p) for p in sorted(Path('cache').glob('*/summary.json'))]
def frame(m):
    arr=load(m['tag'],'AllRuns')
    a={'frequency_MHz':m['freq_MHz'],'gap_mm':m['gap'],'RF_first':m['first'],'RF_last':m['last'],'RF_count':m['count'],'status':m['status'],'track_uid':m['uid'],'RF_4T_begin':m['track_RF1'],'RF_4T_end':m['track_RF4'],'sample_UIDs':m['sample_UIDs'],'full_4T_UIDs':m['n_candidate_uids'],'strict_runs':m['strict_runs'],'strict_per_1000RF':m['strict_runs']/m['count']*1000,'strict_UIDs':arr.uid.nunique(),'longest_run':m['max_streak'],'positive_runs':m['strict_positive'],'negative_runs':m['strict_negative'],'positive_pct':100*m['strict_positive']/len(arr) if len(arr) else None}
    if len(arr):
        u=arr.sum_W_eV
        a.update(mean_dK_eV=u.mean(),median_dK_eV=u.median(),p25_dK_eV=u.quantile(.25),p75_dK_eV=u.quantile(.75))
    for key in ['ion_mean_m3s','ion_peak_m3s','center_ge100_pct','Kmin','Kmax','Knet','W4','C4','strict_in4','complete_strict_traces','max_residual_eV']+[t+'_'+s for t in ['E100','N80'] for s in ['max_u_ms','min_u_ms','smin_mm','smax_mm','maxjump_mm','pastmid_bins']]:
        a[key]=m[key]
    return a
def styles(w):
    navy='#14344B';green='#08716A'
    def fm(**k):return w.add_format({'font_name':'Arial','font_size':10,'valign':'vcenter',**k})
    return [fm(font_color='white',bg_color=navy,bold=True),fm(font_color='white',bg_color=green,bold=True),fm(num_format='0.00000000E+00'),fm(num_format='0.000000'),fm(font_color=navy,bg_color='#E5F2F1',bold=True),fm(font_color=navy,text_wrap=True)]
def sheet(w,sty,k,df):
    s=w.add_worksheet(k);s.set_tab_color('#0A736C' if k in ['Track','Sheath4T','Ionization','Summary','AllRuns'] else '#436379')
    s.set_zoom(85);s.freeze_panes(1,1);s.set_row(0,24)
    for i,h in enumerate(df.columns):
        s.set_column(i,i,max(14,min(38,len(h)+4)) if h not in ['status','case'] else 30)
        s.write(0,i,str(h),sty[int(i<3)])
    if len(df):s.autofilter(0,0,len(df),df.shape[1]-1)
    f=[sty[2] if ('_s'==k[-2:] or 'm3s' in k or 'residual' in k or 'turn_t_s'==k) else sty[3] if df[k].dtype.kind=='f' else None for k in df.columns]
    for i,row in enumerate(df.itertuples(index=False,name=None),start=1):
        for j,v in enumerate(row):
            if not pd.isna(v):s.write(i,j,v,f[j])
def notes(w,sty,notes):
    s=w.add_worksheet('Readme');s.hide_gridlines(2);s.set_tab_color('#D56932')
    s.set_column(0,0,27);s.set_column(1,1,108);s.freeze_panes(1,0)
    for i,(k,v) in enumerate(notes):
        s.set_row(i,34 if i else 32);s.write(i,0,k,sty[4 if i else 1]);s.write(i,1,v,sty[5 if i else 0])
desc=[
 ('공통 조건','Ar 20 mTorr (2.67 Pa) · 350 K · 상부 250 V peak cos(2πft) · 하부 접지. Liu (2011) Fig. 2 캡션의 1.3 Pa, 22.5 mm와 조건이 다릅니다.'),
 ('공간과 시각','x = 0 하부 접지, x = L 상부 RF. 위상 0은 상부 전압 최댓값. 1 RF = 1/f. 시간은 해당 궤적 또는 측정 시작 기준입니다.'),
 ('Track · 패널 a, c','한 UID의 연속 4 RF, 주기당 500점. t_RF와 x_mm, t_K_RF와 K_eV를 각각 짝지으세요. K는 3방향 운동에너지이며 속도는 위치보다 0.5 PIC step 앞섭니다.'),
 ('Track · 에너지 수지','deltaW_eV는 전기장의 일, deltaC_eV는 해당 전자의 충돌 에너지 변화. 둘 다 그림 첫 표본 기준 누적값입니다. Kx_eV는 축방향만 계산합니다.'),
 ('Phase · Sheath4T','RF 전체 평균의 위상 200칸. 4회 반복한 표가 Sheath4T입니다. 시간에 따른 이온화율은 기댓값입니다. Rion_xmean_m3s는 공간 평균입니다.'),
 ('E100 · 패널 a, b','양 전극에서 시작한 |평균 E| > 100 V/m의 첫 경계입니다. 전극에 연결된 영역만 쓰고 두 격자 사이를 선형 보간했습니다.'),
 ('N80 · 비교용','평균 ne / 평균 ni = 0.8의 첫 교차입니다. 기존 반사 판별의 국소 밀도비 조건에서 착안했습니다. 논문 기준과 구분합니다.'),
 ('u_powered_ms','u = d(L − x상부)/dt, 팽창이 양수입니다. 200칸 주기 중앙차분을 사용합니다. _sg9_는 보조 열로, 9점 3차 Savitzky–Golay 후 차분입니다.'),
 ('주의','전기장 경계가 멀리 이동하면 미분에 큰 스파이크가 생깁니다. past_mid는 간극 중앙을 넘어간 위상입니다. 원시 속도 피크를 가열 속도로 단정하지 마세요.'),
 ('Turns · Returns','4 RF 창의 반사와 완전한 왕복입니다. side 1은 상부, 0은 하부입니다. x_track_interp_mm은 위치 표본으로 보간한 회전 위치입니다.'),
 ('AllRuns · Strict','전체 측정에서 상부 출구 기준 무충돌 0.90–1.10 RF가 2회 이상 이어진 구간 및 개별 왕복. run은 조건 내 식별자입니다. 출구는 0.75 L입니다.'),
 ('StrictContacts','해당 연속 구간에서 기록된 양쪽 반사입니다. 입·출구는 0.25 L 또는 0.75 L 기준면이며 실제 반전 위치는 저장되지 않습니다. 회전시각은 turn_t_s입니다.'),
 ('시간 원점','Track, Turns, Returns는 4주기 창 시작이 0 RF입니다. Strict, StrictContacts와 AllRuns는 전체 측정 시작이 0 RF입니다. *_rel_RF는 각 구간 첫 상부 출구가 0입니다.'),
 ('열 이름','*_mm, *_cm, *_eV, *_Vm, *_ms, *_ns, *_s, *_m3s는 각각 mm, cm, eV, V/m, m/s, ns, s, m⁻³ s⁻¹입니다. 빈 셀은 관측값 없음입니다.'),
 ('해석','선택한 한 전자는 전체 분포를 대표하지 않습니다. sum_W_eV는 연속 왕복의 첫 회부터 마지막까지 누적한 값이며 플라즈마 전체 흡수전력이 아닙니다.')]
def save_csv(d,k,df):
    df.to_csv(d/(k+'.csv'),index=False,encoding='utf-8-sig',float_format='%.15g')
def case(m):
    tag=m['tag']; n=name(m);d=CSV/n;d.mkdir(exist_ok=True)
    w=xlsxwriter.Workbook(str(XL/(n+'.xlsx')),{'constant_memory':True,'strings_to_urls':False})
    sty=styles(w)
    lines=[('eduPIC   /   Liu Fig. 2',f"{m['freq_MHz']} MHz     ·     {m['gap']} mm      |      UID {m['uid']}"),
    ('측정 구간',f"배경 RF {m['first']}–{m['last']} ({m['count']} RF)     ·     궤적 RF {m['track_RF1']}–{m['track_RF4']}     ·     {m['status']}"),
    ('두 행렬 · 패널 a','Ionization은 m⁻³ s⁻¹, Field는 V/m입니다. 맨 위 행은 RF 위상이며 첫 열은 x(mm)입니다. 그림은 위상을 4회 반복합니다. 원본 격자를 유지합니다.')]
    if tag=='60_15':lines+=[('15 mm 추가 표본','Alt 시트는 같은 시간 창의 UID 191823입니다. 구간 390의 최초 출구 운동에너지는 측정 시작 경계에서 누락되어 빈칸으로 남겼습니다.')]
    notes(w,sty,lines+desc+[('원본 실행',m['run']),('원본 core SHA256',m['core_sha256'])])
    sheet(w,sty,'Summary',pd.DataFrame([frame(m)]))
    for k in ['Track','Sheath4T','Phase','Turns','Returns','AllRuns','Strict','StrictContacts','Selection','TrackAlt','TurnsAlt','ReturnsAlt']:
        if not (mp(tag)/'tables'/(k+'.pkl')).is_file():continue
        df=load(tag,k)
        if k=='Sheath4T':df=df[['t_RF','t_ns']+[x for x in df if x not in ['t_RF','t_ns']]]
        sheet(w,sty,k,df);save_csv(d,k,df)
    b=np.load(mp(tag)/'native.npz')
    phases=load(tag,'Phase').phase_RF
    x=np.linspace(0,m['gap'],m['nx'])
    for title,key in [('Ionization','I'),('Field','E')]:
        v=b[key];s=w.add_worksheet(title);s.set_tab_color('#08716A');s.freeze_panes(1,1);s.set_zoom(80)
        s.set_column(0,200,17);s.set_row(0,24)
        s.write(0,0,'x_mm / t_RF',sty[0]);s.write_row(0,1,phases.tolist(),sty[1])
        for j,row in enumerate(v):
            s.write_number(j+1,0,x[j],sty[4]);s.write_row(j+1,1,row.tolist(),sty[2])
        with (d/(title+'.csv')).open('w',encoding='utf-8-sig') as h:
            h.write('x_mm / t_RF,'+','.join('%.7f'%t for t in phases)+'\n')
            np.savetxt(h,np.c_[x,v],fmt=['%.12g']+['%.10g']*200,delimiter=',')
    w.close()
    savej(m,d/'metadata.json')
    print(n,(XL/(n+'.xlsx')).stat().st_size,flush=True)
def summary():
    ms=cases()
    w=xlsxwriter.Workbook(str(ROOT/'BRH_summary.xlsx'),{'constant_memory':True,'strings_to_urls':False})
    sty=styles(w)
    notes(w,sty,[('eduPIC   /   BRH','13.56 MHz & 60 MHz     |     Liu (2011) Fig. 2 형식의 기존 측정 후처리'),
        ('Summary','gap별 요약. strict_per_1000RF는 1,000 RF당 구간 수입니다. positive_pct는 구간 중 순증가 비율입니다. Kmin~C4는 4 RF 단일 표본에만 해당됩니다.'),
        ('사용법','예시 50, 14, 15 mm의 앞부분 시트와 전체 간극의 표를 함께 제공합니다. 원본 해상도 이온화율과 전기장은 개별 조건 파일을 이용하세요.'),
        ('상태','13.56 MHz는 1,000 RF 상한 및 전체 기준 미충족. 60 MHz의 12·14 mm는 탐색 종료, 15·20 mm는 종전 기준 충족. 각 측정 길이가 다릅니다.'),
        ('WorkByMotion','연속 왕복 도중 반사 시점의 위상평균 경계 속도로 팽창 및 수축을 구분했습니다. 각 반사의 기준면 진입~이탈 간 전기장 일을 모았습니다. both는 양쪽 전극입니다.'),
        ('RunBudget','첫 상부 출구부터 마지막 상부 출구까지 반사를 포함한 진입~이탈 구간과 그 외 비행 구간으로 나누었습니다. 첫 출구 직전의 반사는 제외합니다.'),
        ('누락','60 MHz·15 mm 구간 390은 측정 시작 전에 진입하여 첫 출구 에너지의 독립 기록이 없습니다. 누적 일은 왕복 장부에서 확인됩니다.')]+desc)
    data=pd.DataFrame([frame(m) for m in ms])
    sheet(w,sty,'Summary',data);save_csv(CSV,'Summary',data)
    from work import groupwork
    for k,df in zip(['WorkByMotion','RunBudget','Histogram'],groupwork()):sheet(w,sty,k,df)
    for t in ['1356_50','60_14','60_15']:
        for k in ['Track','Sheath4T','Returns','Turns']:
            df=load(t,k)
            if k=='Sheath4T':df=df[['t_RF','t_ns']+[x for x in df if x not in ['t_RF','t_ns']]]
            sheet(w,sty,'g'+t.split('_')[1]+'_'+k,df)
    for k in ['AllRuns','Strict','StrictContacts','Phase','Track','Returns','Turns']:
        df=pd.concat([load(m['tag'],k).assign(case=name(m)) for m in ms if len(load(m['tag'],k))],ignore_index=True)
        df=df[['case']+[x for x in df if x!='case']]
        sheet(w,sty,k,df)
    w.close()
if __name__=='__main__':
    for m in cases():
        if len(sys.argv)>1 and m['tag'] not in sys.argv[1:]:continue
        case(m)
    summary()
