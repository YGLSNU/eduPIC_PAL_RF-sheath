from tables import *
import openpyxl,sys,lxml.etree as xml,re
from collections import Counter
def test_cells(path,frames):
    count=0
    with ZipFile(path) as z:
        assert not z.testzip()
        names=[el.attrib['name'] for el in xml.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')]
        for key,b in frames.items():
            fname='xl/worksheets/sheet'+str(names.index(key)+1)+'.xml'
            h=z.read(fname)
            vs=np.fromiter((float(v) for v in re.findall(rb'<v>([-.Ee0-9+]+)</v>',h)),float)
            if isinstance(b,np.ndarray):
                want=b.ravel()
            else:
                want=b.select_dtypes('number').to_numpy().astype(float).ravel()
                want=want[~np.isnan(want)]
            assert vs.size==want.size,(key,vs.size,want.size)
            assert np.allclose(vs,want,rtol=1e-12,atol=1e-18),(path,key)
            count+=len(vs)
    return count
def run():
    cnt=0
    ms=cases();assert len(ms)==15
    for m in ms:
        tag=m['tag'];s=load(tag,'Track');ph=load(tag,'Phase');p=mp(tag)
        f=m['freq_MHz']*1e6
        assert np.allclose((s.t_s-m['t0'])*f,s.t_RF+m['offset'],atol=1e-7,rtol=0)
        assert len(s)==2000 and s.uid.nunique()==1 and s.residual_eV.abs().max()<1e-7
        assert (s.Kx_eV<=s.K_eV+1e-6).all()
        assert len(ph)==200
        for k in ['E100','N80']:
            u=ph[k+'_u_powered_ms']
            assert abs(u.mean())<1e-6
            x=ph[k+'_x_powered_mm'].values
            expected=-(np.roll(x,-1)-np.roll(x,1))*f/10
            assert np.allclose(u,expected,atol=.00001)
        n=name(m)
        data={}
        for t in (p/'tables').glob('*.pkl'):
            k=t.stem
            df=load(tag,k)
            if k=='Sheath4T':df=df[['t_RF','t_ns']+[x for x in df if x not in ['t_RF','t_ns']]]
            data[k]=df
            assert len(pd.read_csv(CSV/n/(k+'.csv')))==len(df)
        for title,key in [('Ionization','I'),('Field','E')]:
            arr=np.load(p/'native.npz')[key]
            a=np.loadtxt(CSV/n/(title+'.csv'),delimiter=',',skiprows=1)
            assert np.allclose(a[:,1:],arr,rtol=1e-9)
            data[title]=np.r_[ph.phase_RF.values,np.c_[np.linspace(0,m['gap'],len(arr)),arr].ravel()]
        k=test_cells(XL/(n+'.xlsx'),data)
        print(tag,k,flush=True);cnt+=k
    print('Verified',cnt,'numeric xlsx cells,',sum(m['strict_runs'] for m in ms),'runs and',sum(m['sample_UIDs'] for m in ms),'traced UIDs by gap')
if __name__=='__main__':run()
