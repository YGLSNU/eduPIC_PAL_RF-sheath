"""Regenerate the additional BRH report tables and plots from the archived run.
Usage: python field_report.py /path/to/261124_BRH_gap20-80_step5 output_folder
Requires Python 3.11+, pandas, NumPy 2, Matplotlib and a Korean-capable font.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import io,sys,hashlib,json,zipfile
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_text())
def fullwork(root,d,index):
    with zipfile.ZipFile(next(d.glob('*_BRH_data_p01.zip'))) as z:
        manifest=json.loads(z.read('payload_manifest.json'))
    spec=manifest['files']['work_sum_eV.npy']
    assert len(spec['parts'])==1
    for name in reversed(manifest['archives']):
        path=d/name
        with zipfile.ZipFile(path) as z:
            if 'work_sum_eV.npy' not in z.namelist():continue
            assert sha(path)==index[path.relative_to(root).as_posix()]['sha256']
            b=z.read('work_sum_eV.npy')
            assert hashlib.sha256(b).hexdigest()==spec['sha256']
            return np.load(io.BytesIO(b),allow_pickle=False)
    raise RuntimeError('Work array missing')
def run(root,out):
    out.mkdir(parents=True,exist_ok=True)
    gap=pd.read_csv(root/'comparison/data/gap_parameters.csv').set_index('gap_mm')
    cf=pd.read_csv(root/'collisionfree_review/collisionfree_gap_summary.csv').set_index('gap_mm')
    status=pd.read_csv(root/'comparison/data/gap_status.csv').set_index('gap_mm')
    idx=read(root/'files.json')
    params=read(root/'config.json')
    rows=[];checks=[]
    for g,item in status.iterrows():
        d=root/f'{g}mm'
        rec=dict(gap_mm=g,status=item.status,RF_checkpoint=int(item.checkpoint_RF),measured_RF=int(item.measured_RF))
        if item.status=='extinguished':
            assert not item.measured_RF
            checks.append(rec)
            continue
        s=read(d/'measurement_summary.json')
        assert s['first_RF']==item.RF_first and s['last_RF']==item.RF_last and item.measured_RF==1000
        a=s['background_and_BRH_assessment']
        x=a['BRH'];w=x['candidate_signed_work_eV']
        checks.append(dict(**rec,first_RF=s['first_RF'],last_RF=s['last_RF'],background_passed=a['background_passed'],
            particle_count_passed=a['particle_count_stationarity']['passed'],all_passed=a['passed'],
            assessment_reason=a['reason'],original_candidate_returns=x['candidate_returns'],candidate_UIDs=x['distinct_candidate_UIDs'],
            original_fraction_passed=x['fraction_passed'],original_W_passed=x['work_passed'],original_W_eV=w['estimate'],
            original_W_width_eV=w['half_width'],original_W_first_last_eV=w['first_last_change'],original_W_tolerance_eV=x['work_tolerance_eV']))
        z=gap.loc[g];b=cf.loc[g]
        raw=fullwork(root,d,idx)
        step=1.e-3*g/(raw.shape[0]-1)
        assert raw.shape[1]==200
        px=raw*params['weight']*1.60217662e-19/(params['fictive_area_m2']*step*s['duration_s']/200)
        px[[0,-1]]*=2
        npower=px.mean(axis=1)
        def integral(y):return np.trapezoid(y,dx=step)
        n=(len(raw)-1)//4
        assert 4*n+1==len(raw)
        parts=[integral(npower[:n+1]),integral(npower[n:3*n+1]),integral(npower[3*n:])]
        pos=integral(px.clip(min=0).mean(axis=1))
        neg=integral(px.clip(max=0).mean(axis=1))
        assert np.isclose(sum(parts),pos+neg,rtol=1e-9)
        assert np.isclose(integral(npower),z.electron_field_power_Wm2,rtol=1e-6)
        core=next(d.glob('*_core.zip'))
        assert sha(core)==idx[core.relative_to(root).as_posix()]['sha256']
        with zipfile.ZipFile(core) as f:ion=np.loadtxt(f.open('ioniz_xt.dat'))
        assert np.isclose(integral(ion.mean(axis=1)),z.mean_ionization_m3s*g/1000,rtol=1.e-6)
        rows.append(dict(gap_mm=g,RF_first=s['first_RF'],RF_last=s['last_RF'],background_passed=a['background_passed'],
            n_e_m3=z.ne_volume_m3,T_eff_eV=z.Te_energy_equiv_eV,central_E_ge20eV_pct=z.central_fraction_E_ge20eV*100,
            K_out_mean_eV=z.upper_Eout_mean_eV,Kx_out_mean_eV=z.upper_Exout_mean_eV,ionization_volume_m3s=z.mean_ionization_m3s,
            ionization_area_m2s=z.mean_ionization_m3s*g/1000,P_net_Wm2=z.electron_field_power_Wm2,P_40RF_variation_Wm2=b.power_40RF_variation_Wm2,
            P_map_positive_Wm2=pos,P_map_negative_Wm2=neg,P_lower_quarter_Wm2=parts[0],P_middle_half_Wm2=parts[1],
            P_upper_quarter_Wm2=parts[2],P_map_minus_balance_Wm2=sum(parts)-z.electron_field_power_Wm2,
            strict_runs=b.collisionfree_observed_runs_ge2,strict_events=b.collisionfree_second_plus_returns,
            strict_W_per_event_eV=b.strict_mean_signed_work_eV))
        if g==50:
            images(out,px,ion,g)
            ph=[]
            for i in range(200):
                ph.append(dict(phase_T=(i+.5)/200,integrated_power_Wm2=integral(px[:,i]),
                      integrated_ionization_m2s=integral(ion[:,i])))
            pd.DataFrame(ph).to_csv(out/'phase_50mm.csv',index=False,float_format='%.10g')
    pd.DataFrame(checks).to_csv(out/'convergence.csv',index=False,float_format='%.10g')
    r=pd.DataFrame(rows)
    r.to_csv(out/'scan.csv',index=False,float_format='%.11g')
    discharge(out,r)
def style():
    names=set(x.name for x in font_manager.fontManager.ttflist)
    font=next(f for f in ['Noto Sans CJK KR','Noto Sans CJK JP','Malgun Gothic','AppleGothic','NanumGothic','DejaVu Sans'] if f in names)
    plt.rcParams.update({'font.family':font,'font.size':11.5,'axes.unicode_minus':False,'axes.titlecolor':'#143f53','axes.labelcolor':'#1b3a4c','axes.titlepad':10,'axes.titleweight':'bold','axes.titlesize':13,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#92aab1','xtick.color':'#304e60','ytick.color':'#304e60','axes.axisbelow':True})
    plt.rcParams['font.family']=[font,'DejaVu Sans']
def images(out,a,b,g):
    style()
    fig,axs=plt.subplots(1,2,figsize=(11.6,4.65),layout='constrained')
    for ax,q,cmap,lo,hi,name,unit in zip(axs,[a/1000,b/1.e20],['RdBu_r','viridis'],[-24,0],[24,2.2],['전자에 대한 전기장 일','전자 충돌 이온화율'],['kW/m³','10²⁰ m⁻³ s⁻¹']):
        m=ax.imshow(q,extent=[0,1,0,g],origin='lower',aspect='auto',vmin=lo,vmax=hi,cmap=cmap,interpolation='nearest')
        ax.set(title=name+'  ('+unit+')',ylabel='하부 접지 전극에서의 거리 (mm)',xlabel='상부 RF 위상 t/T',xticks=[0,.25,.5,.75,1])
        for v in [g/4,g*.75]:
            ax.axhline(v,ls='--',lw=.8,c='#263547' if lo<0 else '#ffffff',alpha=.8)
        fig.colorbar(m,ax=ax,shrink=.96,pad=.02,extend='both' if lo<0 else 'max')
    fig.savefig(out/'phase.png',dpi=200,bbox_inches='tight',pad_inches=.12);plt.close(fig)
def discharge(out,r):
    style()
    fig,axes=plt.subplots(2,2,figsize=(11.6,6.35),layout='constrained')
    specs=[(r.n_e_m3/1.e15,'체적 평균 전자 밀도','10¹⁵ m⁻³'),(r.central_E_ge20eV_pct,'중앙 10%에서 20 eV 이상인 전자 표본','분율 (%)'),
           (r.ionization_volume_m3s/1e19,'단위 부피당 이온화율','10¹⁹ m⁻³ s⁻¹'),(r.ionization_area_m2s/1e18,'단위 전극 면적당 이온화율','10¹⁸ m⁻² s⁻¹')]
    for ax,(values,name,unit) in zip(axes.flat,specs):
        ax.grid(axis='y',lw=.6,color='#cdd8dc')
        ax.plot(r.gap_mm,values,lw=1.8,c='#266978')
        peak=values.idxmax()
        for passed,sub in r.groupby('background_passed'):
            ax.scatter(sub.gap_mm,values[sub.index],color='#266978' if passed else 'white',edgecolors='#266978',s=40,zorder=4)
        ax.set(title=name,ylabel=unit,xlim=(28,82),xticks=np.arange(30,81,10))
        if '이온화율' in name:
            ax.annotate(str(int(r.gap_mm[peak]))+' mm',(r.gap_mm[peak],values[peak]),xytext=(5,8),textcoords='offset points',c='#954715',weight='bold')
            ax.set_ylim(top=values.max()*1.13)
            ax.scatter(r.gap_mm[peak],values[peak],s=46,color='#bf551b',zorder=5)
    for ax in axes[1]:ax.set_xlabel('전극 간격 (mm)')
    fig.savefig(out/'discharge.png',dpi=200,bbox_inches='tight',pad_inches=.12);plt.close(fig)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
