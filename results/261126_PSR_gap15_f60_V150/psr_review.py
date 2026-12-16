"""Recreate the supplemental PSR review using only the files under a completed export.

Run python psr_review.py <export>. Requires Python 3.11, pandas, numpy, matplotlib.
The block input table is built from the archived analyze.py sheath_harmonics.csv and
analysis.json for each block. Use their signed U_sp + U_bulk + U_sg convention.
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

def load(f):return json.loads(f.read_text())
def save(f,obj):f.write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
def extract(blocks,folder):
    rows=[]
    for b in blocks:
        p=Path(b)
        a=load(p/'analysis/analysis.json')
        k=load(p/'block.json')
        s=pd.read_csv(p/'analysis/sheath_harmonics.csv')
        volt=['U_sp_V','U_sg_V','U_bulk_V']
        use=s[s.quantity.isin(volt)].copy()
        use['phasor']=use.peak_amplitude_SI*np.exp(1j*np.deg2rad(use.phase_deg))
        x=use.pivot(index='harmonic',columns='quantity',values='phasor')
        assert x.shape==(65,3)
        y=pd.DataFrame(index=x.index)
        y['RF_first']=k['RF_first'];y['RF_last']=k['RF_last']
        y['valid_sheath_fraction']=a['sheath_valid_fraction']
        y['LC_time_median_MHz']=a['mean_f_PSR_est_Hz_approx']/1e6 if a['mean_f_PSR_est_Hz_approx'] else np.nan
        for name in volt:
            z=x[name].to_numpy()
            y[name+'_real']=z.real;y[name+'_imag']=z.imag
        y['sheath_phase_separation_deg']=np.abs(np.angle(x.U_sp_V*np.conj(x.U_sg_V),deg=True))
        y['sum_amplitude_V']=np.abs(x.U_sp_V+x.U_sg_V+x.U_bulk_V)
        y['sheath_residual_V']=np.abs(x.U_sp_V+x.U_sg_V)
        rows.append(y.reset_index())
    pd.concat(rows).to_csv(folder/'sheath_voltage_blocks.csv',index=False)

def review(out):
    folder=out/'data'
    state=load(out/'status.json')
    ss=state['assessment'];bg=state['latest_background_window']
    summary=load(folder/'PSR_summary.json')
    a=pd.read_csv(folder/'harmonic_block_statistics.csv').set_index('harmonic')
    b=pd.read_csv(folder/'harmonic_power_block_statistics.csv').set_index('harmonic')
    steps=pd.read_csv(folder/'sheath_voltage_blocks.csv')
    assert a.index.tolist()==b.index.tolist()==list(range(65))
    assert np.all(a.total_RF==state['measured_RF']) and np.all(a.blocks*20==a.total_RF)
    assert len(steps)==65*int(a.blocks.iloc[0])
    j=a.J_coherent_mean_peak_Am2
    jrel=j/j[1]
    orders=ss['resolved_orders']
    even=[k for k in orders if k%2==0]
    f=pd.DataFrame(index=a.index)
    f['MHz']=a.frequency_Hz/1e6
    f['J_peak_Am2']=j;f.loc[0,'J_peak_Am2']=np.nan
    f['J_DC_signed_Am2']=a.J_DC_mean_Am2
    f['J_percent_of_J1']=jrel*100;f.loc[0,'J_percent_of_J1']=np.nan
    f['J_phase_aligned_deg']=a.J_aligned_phase_deg
    f['J_variation_Am2']=a.J_variation_indicator_Am2
    f['resolved_by_controller']=f.index.isin(orders)
    f['variation_fraction']=ss['relative_complex_uncertainty']
    f['phase_indicator_deg']=ss['phase_uncertainty_deg']
    f['first_last_fraction']=ss['relative_first_last_drift']
    f.loc[0,['variation_fraction','phase_indicator_deg','first_last_fraction']]=np.nan
    f['meets_all_three']=f.resolved_by_controller & (f.variation_fraction<.05) & (f.phase_indicator_deg<5) & (f.first_last_fraction<.05)
    for col in ['terminal_P','electron_P','electron_ground_region','electron_mean_bulk_region','electron_powered_region']:
        f[col+'_Wm2']=b[col+'_Wm2_RF_weighted_mean']
    f['electron_indicator_Wm2']=b.electron_P_Wm2_variation_indicator
    f['valid_sheath_blocks']=steps.groupby('harmonic').sum_amplitude_V.count()
    for col in ['U_sp_V','U_sg_V','U_bulk_V']:
        z=steps[col+'_real']+1j*steps[col+'_imag']
        f[col+'_coherent_peak']=abs(z.groupby(steps.harmonic).mean())
        f[col+'_average_peak']=abs(z).groupby(steps.harmonic).mean()
    f['sheath_phase_separation_deg_avg']=steps.groupby('harmonic').sheath_phase_separation_deg.mean()
    f['sheath_residual_V_avg']=steps.groupby('harmonic').sheath_residual_V.mean()
    assert np.allclose(f.electron_P_Wm2,f.electron_ground_region_Wm2+f.electron_mean_bulk_region_Wm2+f.electron_powered_region_Wm2,rtol=1e-6,atol=1e-7,equal_nan=True)
    assert np.allclose(steps[steps.harmonic.eq(1)].sum_amplitude_V.dropna(),150,rtol=1e-5)
    assert steps[steps.harmonic.ge(2)].sum_amplitude_V.max()<1.e-4
    f.to_csv(folder/'orders_current_voltage_power.csv',float_format='%.12g')
    thd=100*np.linalg.norm(jrel.loc[2:])
    pe=summary['mean_electron_net_Wm2']
    positive=summary['mean_electron_positive_Wm2'];negative=summary['mean_electron_negative_Wm2']
    assert abs(pe-positive-negative)<1.e-7
    high=f.loc[2:]
    highP=high.electron_P_Wm2.sum()
    residual=pe-f.electron_P_Wm2.sum()
    sheaths=steps.query('harmonic==2')
    approx=sheaths.LC_time_median_MHz.dropna()
    fail=list(f.index[f.resolved_by_controller&~f.meets_all_three])
    power_width=ss['electron_power_uncertainty_Wm2']
    power_drift=ss['electron_power_first_last_drift_Wm2']
    power_tol=max(1.,abs(pe)*.05)
    assert ss['passed']==(1 in orders and not fail and max(power_width,power_drift)<power_tol)
    extra={'RF_start':3023,'RF_end':state['completed_RF'],'measured_RF':state['measured_RF'],'status':state['status'],
        'resolved_orders':orders,'even_resolved':even,'resolved_orders_failing_any_stop_indicator':fail,
        'controller_passed':ss['passed'],'latest_background':bg,'THD_all_2_to_64_coherent_percent':float(thd),
        'THD_resolved_only_percent':float(100*np.linalg.norm(jrel.loc[orders[1:]])),
        'P_e_direct_Wm2':pe,'P_e_positive_Wm2':positive,'P_e_negative_Wm2':negative,'P_e_DC_Wm2':float(f.electron_P_Wm2[0]),
        'P_e_fundamental_Wm2':float(f.electron_P_Wm2[1]),'P_e_n2_to_64_Wm2':float(highP),'P_e_remainder_Wm2':float(residual),
        'P_e_n2_to_64_ground_bulk_powered_Wm2':[float(high[k+'_Wm2'].sum()) for k in ('electron_ground_region','electron_mean_bulk_region','electron_powered_region')],
        'n2_sheath_phase_separation_deg_mean':float(sheaths.sheath_phase_separation_deg.mean()),
        'n2_sheath_sum_magnitude_V_mean':float(sheaths.sheath_residual_V.mean()),
        'n2_sheath_magnitude_V_mean_powered_ground':[float(f.U_sp_V_average_peak[2]),float(f.U_sg_V_average_peak[2])],
        'LC_median_of_block_time_medians_MHz':float(approx.median()),'LC_blocks':len(approx),
        'valid_sheath_blocks':int(f.valid_sheath_blocks[2]),'P_e_block_width_Wm2':power_width,'P_e_first_last_drift_Wm2':power_drift,
        'P_e_stop_tolerance_Wm2':power_tol,'PSR_inference':'not_established'}
    save(folder/'PSR_review.json',extra)
    fonts=[x.name for x in font_manager.fontManager.ttflist]
    font=next((f for f in ('Noto Sans CJK KR','Noto Sans CJK JP','NanumGothic','Malgun Gothic','AppleGothic') if f in fonts),'sans-serif')
    plt.rcParams.update({'font.family':font,'axes.unicode_minus':False,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#93a6ae','axes.titleweight':'bold','axes.titlecolor':'#143f53','axes.titlesize':13,'font.size':10.5,'axes.titlepad':12})
    navy,teal,orange,gray='#17465d','#00776e','#bc511e','#718993'
    fig,axes=plt.subplots(2,2,figsize=(12.5,8.1),layout='constrained')
    for ax in axes.flat:ax.grid(axis='y',alpha=.25);ax.set_axisbelow(True)
    ax=axes[0,0]
    for flag,color,label,m in [(True,teal,'식별','o'),(False,gray,'미식별','x')]:
        ff=f.loc[1:32].query('resolved_by_controller==@flag')
        ax.scatter(ff.index,ff.J_peak_Am2,color=color,label=label,marker=m,s=27)
    ax.set(yscale='log',ylabel='전류밀도 진폭 (A/m²)',title='단자 전류의 복소 평균',xlabel='고조파 차수 n',xticks=[1,3,5,7,9,11,13,15,17,20,24,28,32])
    ax.legend(frameon=False)
    ax=axes[0,1];n=np.arange(1,12)
    for col,c,name in [('U_sp_V_average_peak',orange,'상부 쉬스'),('U_sg_V_average_peak',navy,'하부 쉬스'),('U_bulk_V_average_peak',teal,'벌크')]:
        ax.plot(n,f.loc[n,col],marker='o',markerfacecolor='white' if c==navy else c,color=c,label=name,ms=4,ls='--' if c==navy else '-')
    ax.set(yscale='log',xticks=n,xlabel='고조파 차수 n',ylabel='전압 진폭 (V)',title='영역별 전압 진폭의 블록 평균')
    ax.legend(frameon=False,ncol=3,fontsize=9)
    ax=axes[1,0];x=np.arange(4)
    for i,(col,c,name) in enumerate([('electron_ground_region',navy,'하부'),('electron_mean_bulk_region',teal,'벌크'),('electron_powered_region',orange,'상부')]):
        ax.bar(x+.22*(i-1),[f.loc[k,col+'_Wm2'] for k in [3,7,9]]+[high[col+'_Wm2'].sum()],.21,color=c,label=name)
    ax.axhline(0,color=navy,lw=.8);ax.legend(frameon=False,ncol=3,fontsize=9,loc='lower center')
    ax.set(xticks=x,xticklabels=['3차','7차','9차','2–64차 합'],title='영역별 전자 전력과 상쇄',ylabel='전기장이 준 전력 (W/m²)')
    lo,hi=ax.get_ylim();ax.set_ylim(lo-.17*(hi-lo),hi)
    ax=axes[1,1];x=np.arange(len(orders))
    ax.bar(x-.18,100*f.loc[orders,'variation_fraction'],.35,color=navy,label='복소 변동')
    ax.bar(x+.18,100*f.loc[orders,'first_last_fraction'],.35,color=teal,label='전후반 차이')
    ax.axhline(5,color=orange,ls='--',label='5% 기준')
    ax.set(xticks=x,xticklabels=orders,xlabel='식별된 고조파 차수 n',ylabel='상대 크기 (%)',title='식별한 전류 성분의 변동')
    ax.legend(frameon=False,ncol=1,fontsize=9,loc='upper left')
    fig.suptitle('PSR · 60 MHz, 15 mm, 150 V peak      |      RF 3023–'+str(state['completed_RF'])+'  ('+str(state['measured_RF'])+' RF)',color=navy,fontsize=14,fontweight='bold')
    fig.savefig(out/'figures/PSR_review.png',dpi=160,bbox_inches='tight')
    plt.close(fig)
    return f,extra
if __name__=='__main__':review(Path(sys.argv[1]))
