from figures import *
from work import groupwork
def motion():
    raw,bud,_=groupwork()
    fig=page('쉬스가 팽창할 때 반사된 전자는 얼마나 에너지를 얻는가','무충돌 연속 왕복 표본    ·    상·하부 합산')
    tags=['1356_50','60_14','60_15']
    cols=[.083,.386,.69];w=.247
    for x,t in zip(cols,tags):
        m=info(t);events=raw[(raw['case']==name(m))&(raw.electrode=='both')]
        tx(fig,x,.827,f"{m['freq_MHz']} MHz   /   {m['gap']} mm",12,ink,True)
        tx(fig,x,.783,'반사 1회당 평균 전기장 일  (eV)',9,dim)
        a=fig.add_axes([x,.452,w,.297]);a.set_ylim(-1.15,1.42)
        a.set_yticks([-1,-.5,0,.5,1]);a.grid(axis='y',lw=.6,color=grey);a.set_axisbelow(True)
        a.axhline(0,lw=.78,c=ink)
        for idx,crit in enumerate(['E100','N80']):
            for j,typ in enumerate(['expansion','contraction']):
                row=events.loc[(events.criterion==crit)&(events.motion==typ)].iloc[0]
                u=row.mean_W_eV
                a.bar(idx+(j-.5)*.38,u,width=.32,color=[teal,blue][j],zorder=2)
                a.text(idx+(j-.5)*.38,u+(.06 if u>0 else -.06),f'{u:+.3f}',color=ink,fontsize=8.8,ha='center',va='bottom' if u>0 else 'top',weight='bold')
        a.set_xlim(-.59,1.59);a.set_xticks([0,1],['전기장 100 V/m','밀도비 0.8'])
        sub=bud.loc[bud.case==name(m)]
        tx(fig,x,.369,'구간당 에너지 수지',10,ink,True)
        for i,(label,amount) in enumerate([('반사를 포함한 구간',sub.encounter_W_eV.mean()),('나머지 비행 구간',sub.outside_W_eV.mean()),('전체 에너지 변화',sub.dK_eV.mean())]):
            tx(fig,x,.314-i*.049,label,9.7,dim if i<2 else ink,i==2)
            tx(fig,x+w,.314-i*.049,f'{amount:+.3f} eV',10,ink if i<2 else teal,i==2,'right')
    hline(fig,.166)
    tx(fig,.045,.13,'■   팽창',10,teal,True);tx(fig,.119,.13,'■   수축',10,blue,True)
    tx(fig,.218,.13,'각 반사 시점에서 해당 전극의 위상평균 경계 속도 부호로 분류했습니다. 두 기준은 같은 전자 기록에 적용했습니다.',9,dim)
    tx(fig,.045,.087,'막대는 기준면 진입부터 이탈까지 전기장이 한 일의 평균입니다. 하단은 첫 상부 출구부터 마지막 상부 출구까지의 구간당 평균입니다.',9.2,ink)
    tx(fig,.045,.045,'반사 구간은 전극에서 0.25 L 이내의 이동을 포함합니다. 경계 속도는 위상평균에서 구한 값이며 개별 반사 순간의 전기장을 직접 측정한 값과 구분합니다.',8.8,dim)
    return fig
def guide():
    fig=page('그림을 읽는 방법과 측정 범위','기존 BRH 측정의 후처리    ·    2026.12.23 KST')
    for x,title,body in [(.046,'01    비교 조건',[
        '논문 캡션의 조건은 1.3 Pa, 22.5 mm입니다. 이번 분석은 기존',
        'Ar 20 mTorr (2.67 Pa) 결과의 표현 방식만 논문에 맞췄습니다.',
        '전극 간극과 측정 길이가 달라 주파수만의 효과로 볼 수 없습니다.',
        '',
        '13.56 MHz    30–80 mm, 5 mm 간격. 모두 1,000 RF 상한에서',
        '종료했고 전체 수렴 기준을 충족하지 못했습니다. 20·25 mm는 소멸.',
        '60 MHz    12 mm 120 RF, 14 mm 80 RF는 탐색 측정입니다.',
        '15·20 mm는 각각 기존 기준을 충족한 220 RF 측정입니다.',
        '10·11 mm는 소멸했고 미완료 조건은 포함하지 않았습니다.']),
        (.525,'02    패널과 시간축',[
        '(a) 이온화율 기댓값을 전체 측정에서 위상별로 평균했습니다.',
        '원본 200칸을 4회 반복했습니다. 0은 상부 전압이 최대인 위상입니다.',
        '컬러바는 조건별로 다릅니다. 위쪽이 RF, 아래쪽이 접지입니다.',
        '',
        '(b) 전극에서 연속된 첫 경계를 선형 보간했습니다. 상부 쉬스 두께',
        'L − x의 주기 중앙차분을 사용하며 양수는 팽창입니다. 100 V/m',
        '기준은 벌크 전기장에도 민감해 미분값이 튈 수 있습니다.',
        '(c) 총 운동에너지는 같은 UID의 값입니다. 속도는 위치보다',
        '0.5 PIC 시간 간격 앞서며 각 RF 주기당 500점이 저장됐습니다.']),
        (.046,'03    연속 궤적과 사건 기록',[
        '전체 전자의 약 1/1,024에 대해 측정 초반 5 RF 궤적이 저장됐습니다.',
        '끊기지 않은 4주기 중 무충돌 연속 왕복 포함 여부와 왕복 횟수를',
        '우선해 선별했습니다. 에너지 증가 여부는 선택에 사용하지 않았습니다.',
        '13.56 MHz, 50 mm에서는 63개 구간이 상세 궤적과 겹치지 않아',
        '3쪽에 별도 사건 표본을 제시했습니다. 중간 궤적은 추정하지 않았습니다.']),
        (.525,'04    구간별 통계',[
        '약 1/16 전자의 기록에서 상부 출구(0.75 L)를 떠나 반대편을 거쳐',
        '다시 상부 출구로 돌아오는 시간을 쟀습니다. 탄성·여기·이온화 충돌이',
        '없고 0.90–1.10 RF인 왕복이 연속 2회 이상이면 한 구간입니다.',
        'ΔK는 각 구간의 첫 왕복까지 포함합니다. 2회차 이후만 집계하는',
        '기존 지표와 다릅니다. 이 값만으로 방전의 가열 최대점을 정할 수 없습니다.'])]:
        y=.810 if title[:2] in ['01','02'] else .382
        tx(fig,x,y,title,11.5,teal,True)
        for j,s in enumerate(body):tx(fig,x,y-.054-j*.034,s,9.5,ink)
    hline(fig,.087)
    tx(fig,.046,.049,'1–2쪽  주파수 비교      /      3쪽  반사 기록      /      4–5쪽  에너지 분석      /      7–17쪽  13.56 MHz      /      18–22쪽  60 MHz',9.4,dim,True)
    return fig
