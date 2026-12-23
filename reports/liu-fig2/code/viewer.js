const db=JSON.parse($('#raw').textContent), pick=$('#which'),kind=$('#method')
const palettes=['f6fafc','cfe6f1','60bac8','28a696','b0d060','ffe986','f79043','cb452c','8c2344'].map(s=>[0,2,4].map(t=>parseInt(s.slice(t,t+2),16)))
for(const [n,d] of Object.entries(db)){const v=document.createElement('option');v.value=n;v.textContent=d.m.freq_MHz+' MHz · '+d.m.gap+' mm'+(n.endsWith('alt')?' (추가)':'');pick.appendChild(v)}
pick.value='60MHz_14mm'
for(let i=0;i<3;i++)$('#act'+i).innerHTML=actions(i,['위치와 이온화율','상부 쉬스 속도','전자 운동에너지'][i])
let heat,lim
function raster(d){
 lim=Math.max(...d.I.map(a=>Math.max(...a)))/1e20
 const z=document.createElement('canvas');z.width=200;z.height=d.I.length;const ctx=z.getContext('2d'),map=ctx.createImageData(200,d.I.length)
 d.I.forEach((row,i)=>row.forEach((v,j)=>{
   const r=Math.min(7.999999,v/(lim*1e20)*8),k=Math.floor(r),off=4*((z.height-1-i)*200+j)
   for(let l=0;l<3;l++)map.data[off+l]=palettes[k][l]+(r-k)*(palettes[k+1][l]-palettes[k][l])
   map.data[off+3]=255
 }))
 ctx.putImageData(map,0,0);return z
}
function data(id){
 const d=db[pick.value],m=d.m,p=kind.value==='E100'?1:4
 const meta=[['주파수 MHz',m.freq_MHz],['간극 mm',m.gap],['기체','Ar 20 mTorr, 350 K, 250 V peak'],['UID',m.uid],['위상평균 RF',m.first+'–'+m.last],['전자 RF',m.track_RF1+'–'+m.track_RF4],['경계',kind.selectedOptions[0].textContent]]
 let title,unit,table,caption
 const ind=id===0?Number($('#mapPick').value):id+2
 if(ind===0){title='전자 위치';unit='cm, mm';table=[['t_RF','x_cm','x_mm','t_ns'],...d.q.map(a=>[a[0],a[1]/10,a[1],a[0]*1000/m.freq_MHz])];caption='연속 궤적 4 RF'}
 if(ind===1){title='쉬스 경계';unit='mm';table=[['t_RF','x_ground_mm','x_powered_mm','s_powered_mm'],...d.f.map(a=>[a[0],a[p],a[p+1],m.gap-a[p+1]])];caption='위상평균 4회 반복'}
 if(ind===2){title='이온화율';unit='m⁻³ s⁻¹';table=[['x_mm / phase_RF',...d.f.slice(0,200).map(a=>a[0])],...d.I.map((a,i)=>[i*m.gap/(d.I.length-1),...a])];caption='1 RF, 원본 공간 격자 및 위상 200칸'}
 if(ind===3){title='상부 쉬스 팽창 속도';unit='m/s';table=[['t_RF','u_powered_ms','u_in_1e6_ms','t_ns'],...d.f.map(a=>[a[0],a[p+2],a[p+2]/1e6,a[0]*1000/m.freq_MHz])];caption='양수는 팽창. 주기 중앙차분'}
 if(ind===4){title='전자 운동에너지';unit='eV';table=[['t_K_RF','K_eV','Kx_eV','dW_eV','dC_eV','t_K_ns'],...d.q.map(a=>[a[2],a[3],a[4],a[5],a[6],a[2]*1000/m.freq_MHz])];caption='위치보다 0.5 PIC step 앞선 시점'}
 return {file:pick.value+'_'+kind.value+'_'+['position','edge','ionization','speed','energy'][ind],title,unit,table,meta,caption,source:m.run}
}
function render(){
 const data=db[pick.value],m=data.m,ratio=kind.value==='N80',p=ratio?4:1
 for(const [k,id] of ['space','speed','energy'].entries()){
   const node=$('#'+id),ctx=node.getContext('2d'),w=node.clientWidth,h=node.clientHeight,dpr=Math.max(1,Math.min(3,window.devicePixelRatio||1))
   if(w<90||!h)continue
   node.width=Math.round(w*dpr);node.height=Math.round(h*dpr);ctx.scale(dpr,dpr)
   const a=46,b=w-28,t=11,bot=h-27,W=b-a,H=bot-t,scale=k===0?m.gap/10:k===1?Math.max(...data.f.map(r=>Math.abs(r[p+2])))/1e6:Math.max(...data.q.map(r=>r[3]))
   const max=k===0?scale:Math.ceil(scale*10.4)/10,min=k===1?-max:0,X=v=>a+v*W/4,Y=v=>bot-(v-min)*H/(max-min)
   if(k===0){ctx.imageSmoothingEnabled=false;for(let j=0;j<4;j++)ctx.drawImage(heat,X(j),t,W/4+.45,H)}
   else{ctx.fillStyle='#dcf5e7';for(const r of data.mark)ctx.fillRect(X(r[0]),t,X(r[1])-X(r[0]),H)}
   ctx.font='11px Arial, sans-serif';ctx.fillStyle='#3e5462';ctx.lineWidth=.8
   function line(x,y,X,Y){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.stroke()}
   for(let j=0;j<=4;j++){
     const n=min+(max-min)*j/4
     ctx.textAlign='right';ctx.fillText(String(+n.toFixed(2)),a-7,Y(n)+3)
     if(k!==0){ctx.strokeStyle=n===0?'#a5b8c2':'#e2eaed';line(a,Y(n),b,Y(n))}
   }
   ctx.textAlign='center'
   for(let j=0;j<=4;j+=(w<620?1:.5)){
      ctx.fillText(j===4?'4 RF':String(j),X(j),h-9);ctx.strokeStyle=k?'#d8e2e8':'#16334440'
      if(Number.isInteger(j))line(X(j),t,X(j),bot)
   }
   function trace(arr,tx,ty,fac,color,wide,dash=[]){
     ctx.beginPath();ctx.strokeStyle=color;ctx.lineWidth=wide;ctx.setLineDash(dash)
     for(let i=0;i<arr.length;i++){let r=arr[i];if(!i)ctx.moveTo(X(r[tx]),Y(r[ty]*fac));else ctx.lineTo(X(r[tx]),Y(r[ty]*fac))}
     ctx.stroke();ctx.setLineDash([])
   }
   ctx.save();ctx.beginPath();ctx.rect(a,t,W,H);ctx.clip();ctx.lineJoin='round'
   if(k===0){
     for(const col of [p,p+1]){
       trace(data.f,0,col,.1,'#fff',2.6,[5,3]);trace(data.f,0,col,.1,'#951670',1.7,[5,3])
     }
     trace(data.q,0,1,.1,'#ffffff',3.7);trace(data.q,0,1,.1,'#102231',1.8)
   }else if(k===1)trace(data.f,0,p+2,1e-6,'#1c548a',1.35)
   else trace(data.q,2,3,1,'#bd451d',1.65)
   ctx.restore()
 }
}
function switchcase(){
 const d=db[pick.value],m=d.m
 heat=raster(d);$('#top').textContent=lim.toFixed(2)
 const status={'measurement_complete':'탐색 측정','measurement_limit_reached':'측정 상한 · 전체 기준 미충족','criteria_met':'기존 기준 충족'}
 $('#state').textContent='UID '+m.uid+'　·　전자 RF '+m.track_RF1+'–'+m.track_RF4+'　·　위상평균 '+m.count+' RF　·　'+status[m.status]+'　·　1 RF = '+(1000/m.freq_MHz).toFixed(2)+' ns'
 let a='선택한 궤적 4주기 안에 무충돌 연속 왕복이 확인되지 않았습니다.'
 if(m.tag==='1356_50')a='표시된 0.996 RF 왕복에는 탄성충돌이 12회 있었습니다. 전체 측정의 무충돌 연속 63구간은 별도 표본입니다.'
 if(m.tag==='60_14')a='같은 전자가 0.935 RF와 1.054 RF에 걸쳐 무충돌로 왕복했습니다. 두 왕복의 에너지 변화는 −2.482 eV입니다.'
 if(m.tag==='60_15'&&!pick.value.endsWith('alt'))a='연속 무충돌 왕복 중 첫 회만 4주기 창에 완전히 들어옵니다. 두 번째 왕복의 끝은 상세 기록 밖입니다.'
 $('#focus').textContent=a
 $('#book').href='https://raw.githubusercontent.com/YGLSNU/eduPIC_PAL_RF-sheath/refs/heads/main/reports/liu-fig2/Excel/'+pick.value.replace('_alt','')+'.xlsx'
 changed()
}
function changed(){
 const e=kind.value==='E100'
 $('#tips').textContent=e?'전극에서 |평균 E| = 100 V/m에 처음 도달한 위치를 사용합니다. 벌크 전기장이 강하면 미분한 속도에 큰 변동이 나타날 수 있습니다.':'비교용으로 평균 전자밀도와 평균 이온밀도의 비가 0.8인 첫 지점을 사용합니다. 논문의 전기장 기준과 다릅니다.'
 render()
}
document.addEventListener('click',async ev=>{
 const btn=ev.target.closest('[data-copy],[data-xlsx]');if(!btn)return
 const raw=data(Number(btn.dataset.copy??btn.dataset.xlsx))
 if(btn.hasAttribute('data-copy'))await copyData(btn,raw);else saveBook(raw)
})
pick.onchange=switchcase;kind.onchange=changed
switchcase();new ResizeObserver(render).observe($('#space'))
