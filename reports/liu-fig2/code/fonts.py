from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.varLib.instancer import instantiateVariableFont
from urllib.request import urlretrieve
p=Path('font');p.mkdir(exist_ok=True)
if not (p/'NotoSansKR.ttf').exists():
    urlretrieve('https://raw.githubusercontent.com/google/fonts/main/ofl/notosanskr/NotoSansKR%5Bwght%5D.ttf',p/'NotoSansKR.ttf')
f=TTFont(p/'NotoSansKR.ttf')
text=''.join(q.read_text() for q in Path('.').glob('*.py'))+'− × Δ μ'
s=subset.Subsetter();s.populate(unicodes=set(map(ord,text))|set(range(32,256))|set(range(0x2070,0x20A0)))
s.subset(f)
for key,wt in [('Regular',400),('Bold',700)]:
    g=instantiateVariableFont(f,{'wght':wt},inplace=False)
    for rec in g['name'].names:
        if rec.nameID in (1,16): rec.string='RF Noto KR'.encode(rec.getEncoding())
        if rec.nameID in (2,17): rec.string=key.encode(rec.getEncoding())
        if rec.nameID==4:rec.string=('RF Noto KR '+key).encode(rec.getEncoding())
        if rec.nameID==6:rec.string=('RFNotoKR-'+key).encode(rec.getEncoding())
    g['OS/2'].usWeightClass=wt
    g.save(p/('RFNotoKR-'+key+'.ttf'))
