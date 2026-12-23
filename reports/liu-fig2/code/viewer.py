from tables import *
db={}
for m in cases():
    tag=m['tag']
    ph=load(tag,'Sheath4T')
    mat=np.load(mp(tag)/'native.npz')['I'].tolist()
    for alt in (['','Alt'] if tag=='60_15' else ['']):
        name1=name(m)+('_alt' if alt else '')
        q=load(tag,'Track'+alt)
        r=load(tag,'Returns'+alt)
        sel=['t_RF']+[crit+'_'+key for crit in ['E100','N80'] for key in ['x_ground_mm','x_powered_mm','u_powered_ms']]
        md={x:m[x] for x in ['tag','freq_MHz','gap','count','track_RF1','track_RF4','run','status']}
        md['uid']=int(q.uid.iloc[0])
        db[name1]=dict(m=md,I=mat,f=ph[sel].values.tolist(),q=q['t_RF x_mm t_K_RF K_eV Kx_eV deltaW_eV deltaC_eV'.split()].values.tolist(),mark=r.loc[(r.side==1)&(r.strict==1),['start_RF','end_RF']].values.tolist())
text=Path('viewer.html').read_text().replace('___EXPORT___',Path('export.js').read_text()).replace('___APP___',Path('viewer.js').read_text()).replace('___DATA___',json.dumps(db,separators=(',',':'),ensure_ascii=False,allow_nan=False))
path=Path('BRH_4RF.html')
path.write_text(text)
with ZipFile(ROOT/'BRH_viewer.zip','w',ZIP_DEFLATED,compresslevel=6) as z:z.write(path)
print(path.stat().st_size,(ROOT/'BRH_viewer.zip').stat().st_size)
