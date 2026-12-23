
const $=s=>document.querySelector(s)
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]))
const bytes=x=>new TextEncoder().encode(x)
const clipboardIcon='<svg aria-hidden="true" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.65" fill="none" stroke-linejoin="round"><path d="M8 5H5a1 1 0 0 0-1 1v14a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V6a1 1 0 0 0-1-1h-3"/><rect x="8" y="2.5" width="8" height="5" rx="1.5"/><path d="M8 12h8m-8 4h6"/></svg>'
const saveIcon='<svg aria-hidden="true" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v11m-4-4 4 4 4-4M4 15v5h16v-5"/></svg>'
const platform='https://github.com/YGLSNU/eduPIC_PAL_RF-sheath'
function actions(id,title){return `<div class="actions"><button class="action copy" data-copy="${id}" title="열 이름과 단위 포함 · 탭 구분 표 복사" aria-label="${esc(title)} 데이터 클립보드 복사">${clipboardIcon}복사</button><button class="action excel" data-xlsx="${id}" aria-label="${esc(title)} Excel 다운로드" title="그래프 값과 측정 조건을 .xlsx로 저장">${saveIcon}Excel</button></div>`}
let noticeTimer
function notify(s){const n=$('#notice');n.textContent=s;n.classList.add('show');clearTimeout(noticeTimer);noticeTimer=setTimeout(()=>n.classList.remove('show'),2600)}
function tsv(mat){return mat.map(row=>row.map(x=>x==null?'':String(x).replace(/[\n\r\t]+/g,' ')).join('\t')).join('\r\n')}
async function copyData(btn,p){
  const t=tsv(p.table)
  let ok=false
  try{await navigator.clipboard.writeText(t);ok=true}catch{
    const tmp=document.createElement('textarea')
    tmp.value=t
    tmp.setAttribute('readonly','')
    tmp.style.cssText='position:fixed;top:0;left:0;opacity:0'
    document.body.append(tmp);tmp.focus();tmp.select()
    try{ok=document.execCommand('copy')}catch{}finally{tmp.remove();btn.focus({preventScroll:true})}
  }
  if(!ok){
    const dlg=$('#manual'), a=dlg.querySelector('textarea')
    a.value=t;dlg.showModal();a.focus();a.select();return
  }
  btn.classList.add('isdone');setTimeout(()=>btn.classList.remove('isdone'),1450)
  notify(`${p.title} · ${p.table.length-1}행을 복사했습니다.`)
}
// Store-only ZIP for a portable OOXML workbook. Text is always an inline string.
const crcTable=Array.from({length:256},(_,c)=>{for(let i=0;i<8;i++) c=c&1?0xedb88320^(c>>>1):c>>>1;return c>>>0})
function zipParts(files){
  const list=[],dir=[]
  const short=n=>[n&255,(n>>>8)&255],long=n=>[...short(n),...short(n>>>16)]
  let offset=0,dsize=0
  for(const [name,body] of Object.entries(files)){
    const b=bytes(body),path=bytes(name);let crc=-1
    for(const c of b)crc=(crc>>>8)^crcTable[(crc^c)&255]
    const common=[...short(20),...short(0x800),0,0,0,0,33,0,...long(~crc),...long(b.length),...long(b.length),...short(path.length),0,0]
    const head=new Uint8Array([80,75,3,4,...common,...path])
    const rec=new Uint8Array([80,75,1,2,20,0,...common,0,0,0,0,0,0,0,0,0,0,...long(offset),...path])
    list.push(head,b);dir.push(rec);offset+=head.length+b.length;dsize+=rec.length
  }
  const end=new Uint8Array([80,75,5,6,0,0,0,0,...short(dir.length),...short(dir.length),...long(dsize),...long(offset),0,0])
  return [...list,...dir,end]
}
function excelCol(i){let s='';for(i++;i;i=Math.floor((i-1)/26))s=String.fromCharCode(65+(i-1)%26)+s;return s}
function workbook(p){
  const xs='http://schemas.openxmlformats.org/spreadsheetml/2006/main',rel='http://schemas.openxmlformats.org/officeDocument/2006/relationships',pkg='http://schemas.openxmlformats.org/package/2006/relationships',mime='application/vnd.openxmlformats-officedocument.spreadsheetml'
  const meta=[['항목','값'],['그래프',p.title],['단위',p.unit],...p.meta,['설명',p.caption],['출처',p.source]]
  const sheets=[['Data',p.table],['Conditions',meta],...(p.extra||[])]
  const files={}
  const decl='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
  files['[Content_Types].xml']=decl+`<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${mime}.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="${mime}.styles+xml"/>${sheets.map((_,i)=>`<Override PartName="/xl/worksheets/sheet${i+1}.xml" ContentType="${mime}.worksheet+xml"/>`).join('')}</Types>`
  files['_rels/.rels']=decl+`<Relationships xmlns="${pkg}"><Relationship Id="rId1" Type="${rel}/officeDocument" Target="xl/workbook.xml"/></Relationships>`
  files['xl/workbook.xml']=decl+`<workbook xmlns="${xs}" xmlns:r="${rel}"><sheets>${sheets.map(([name],i)=>`<sheet name="${esc(name)}" sheetId="${i+1}" r:id="rId${i+1}"/>`).join('')}</sheets></workbook>`
  files['xl/_rels/workbook.xml.rels']=decl+`<Relationships xmlns="${pkg}">${sheets.map((_,i)=>`<Relationship Id="rId${i+1}" Type="${rel}/worksheet" Target="worksheets/sheet${i+1}.xml"/>`).join('')}<Relationship Id="style" Type="${rel}/styles" Target="styles.xml"/></Relationships>`
  files['xl/styles.xml']=decl+`<styleSheet xmlns="${xs}"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><color rgb="FFFFFFFF"/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF126A6D"/><bgColor indexed="64"/></patternFill></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="3"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFill="1" applyFont="1"/><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment wrapText="1" vertical="center"/></xf></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>`
  sheets.forEach(([name,rows],s)=>{
    const cols=rows[0].map((v,j)=>`<col min="${j+1}" max="${j+1}" width="${s===1?(j?83:24):Math.min(52,Math.max(18,String(v).replace(/[^\x00-\x7f]/g,'aa').length+4))}" customWidth="1"/>`).join('')
    const data=rows.map((row,i)=>`<row r="${i+1}" ${!i?'ht="25" customHeight="1"':s===1?'ht="43" customHeight="1"':''}>${row.map((val,j)=>{
      if(val==null||val==='')return ''
      const ref=excelCol(j)+(i+1),style=!i?1:s===1?2:0
      if(typeof val==='number'&&isFinite(val))return `<c r="${ref}" s="${style}"><v>${val}</v></c>`
      return `<c r="${ref}" s="${style}" t="inlineStr"><is><t xml:space="preserve">${esc(val)}</t></is></c>`
    }).join('')}</row>`).join('')
    files[`xl/worksheets/sheet${s+1}.xml`]=decl+`<worksheet xmlns="${xs}"><sheetViews><sheetView workbookViewId="0"><pane xSplit="1" ySplit="1" topLeftCell="B2" activePane="bottomRight" state="frozen"/></sheetView></sheetViews><cols>${cols}</cols><sheetData>${data}</sheetData></worksheet>`
  })
  return new Blob(zipParts(files),{type:mime+'.sheet'})
}
function saveBook(p){
  const url=URL.createObjectURL(workbook(p))
  const a=document.createElement('a');a.href=url;a.download=p.file+'.xlsx'
  document.body.append(a);a.click();a.remove()
  setTimeout(()=>URL.revokeObjectURL(url),60000);notify('Excel 파일을 만들었습니다.')
}

