function paint(cv,vertical=false){
 const g=cv.getContext('2d'),w=cv.width=vertical?1080:1920,h=cv.height=vertical?1920:1080,p=44;
 let bg=g.createLinearGradient(0,0,w,h);bg.addColorStop(0,'#10181c');bg.addColorStop(.45,'#090d10');bg.addColorStop(1,'#0e1317');g.fillStyle=bg;g.fillRect(0,0,w,h)
 function box(x,y,b,h,c='#141b20',r=15,stroke=true){g.beginPath();g.roundRect(x,y,b,h,r);g.fillStyle=c;g.fill();if(stroke){g.strokeStyle=L;g.stroke()}}
 function line(x,y,X,Y,c=L){g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);g.strokeStyle=c;g.stroke()}
 function font(s,b,m){g.font=(b?'bold ':'')+s+'px '+(m?'Consolas':'"Segoe UI"')}
 function txt(t,x,y,s=22,c=W,b=false,m=false,max=1800,align='left'){
 font(s,b,m);t=String(t);if(g.measureText(t).width>max){while(t.length&&g.measureText(t+'…').width>max)t=t.slice(0,-1);t+='…'}
 g.fillStyle=c;g.textAlign=align;g.fillText(t,x,y)
 }
 function para(str,x,y,width,s,rows,c=M){
 font(s,false,false);let arr=str.split(' '),l=''
 for(let a of arr){if(g.measureText(l+a).width>width&&l){if(--rows===0){txt(l+a+'…',x,y,s,c,false,false,width);return}txt(l,x,y,s,c,false,false,width);y+=s*1.32;l=''}l+=a+' '}txt(l,x,y,s,c,false,false,width)
 }
 const v=vertical,tw=w-88,bw=v?tw:1190,top=v?542:281,lh=v?62:35,first=top+(v?140:117),count=v?9:12
 g.save();g.translate(p,35);g.strokeStyle=A;g.lineWidth=4;g.lineJoin='round';g.beginPath();g.moveTo(1,0);g.lineTo(32,13);g.lineTo(63,0);g.lineTo(58,32);g.lineTo(32,51);g.lineTo(6,32);g.closePath();g.stroke();for(let x of [19,45]){g.beginPath();g.arc(x,23,6,0,7);g.stroke()}g.restore()
 txt('BÚHO CONNECT',128,60,32,W,true);txt('2.0',390,60,28,A,true,true);txt('M I X   A N A L Y Z E R',130,88,17,M,true)
 if(!v){txt(D.project,512,62,25,W,true,false,850);txt(date+'   /   '+D.duration+' s   /   '+D.status.bpm+' BPM',513,89,19,M,false,true)}
 else{txt(D.project,p,157,31,W,true,false,tw);txt(date+'   /   '+D.duration+' s   /   '+D.status.bpm+' BPM',p,197,25,M,false,true)}
 box(w-414,39,370,47,'#102927',23,false);txt('●   CONECTADO EN CAPTURA',w-229,70,20,A,true,false,350,'center')
 let alerts=T.filter(alerta).length,over=T.filter(t=>t.peak>0).length
 ;[['PICO DEL MASTER',fmt(master),'dBFS',color(master)],['MARGEN DE SALIDA',fmt(-master),'dB',A],['PISTAS ANALIZADAS',N,active+' con señal',W],['ALERTAS DE PICO',alerts,over+' sobre 0',alerts?pal[over?2:1]:W]].forEach(([lab,val,unit,col],i)=>{
 let width=(tw-(v?16:54))/(v?2:4),x=p+(i%(v?2:4))*(width+(v?16:18)),y=(v?230:121)+(v?Math.floor(i/2)*151:0)
 box(x,y,width,135);txt(lab,x+25,y+39,v?24:20,M,true);txt(val,x+22,y+107,60,col,true,true);txt(unit,x+width-24,y+103,v?26:22,M,false,true,210,'right')
 })
 let list=($('sort').selectedIndex?T:rank).filter(t=>!$('filter').checked||alerta(t))
 pages=Math.max(1,Math.ceil(list.length/count));pg=Math.min(pg,pages-1);shown=list.slice(pg*count,pg*count+count);hits=[]
 let bottom=first+lh*(count-1)+32
 box(p,top,bw,bottom-top);txt('Picos por canal',p+26,top+47,v?35:29,W,true)
 txt((list.length?(pg*count+1)+'–'+(pg*count+shown.length):'0')+' de '+list.length+'   /   dBFS',p+bw-24,top+46,v?25:21,M,false,true,350,'right')
 let start=v?425:455,end=p+bw-(v?155:145),lo=-60,hi=Math.max(6,Math.ceil((rank[0].peak||0)/6)*6),pos=z=>start+(Math.min(hi,Math.max(lo,z))-lo)/(hi-lo)*(end-start)
 for(let z of (v?[-60,-36,-18,0,hi]:[-60,-48,-36,-24,-12,-6,0,hi])){
 txt(z>0?'+'+z:z,pos(z),top+(v?95:83),v?23:17,z===0?W:M,false,true,60,'center')
 line(pos(z),top+(v?103:91),pos(z),bottom-17,'#233039')}
 if(!shown.length)txt('Sin alertas para estos umbrales',p+30,first+15,28,A)
 shown.forEach((t,i)=>{
 let y=first+i*lh,col=color(t.peak),bar=v?21:15
 hits.push([y-lh/2,y+lh/2,t.i])
 if(detail&&sel===t.i)box(p+10,y-lh/2+2,bw-20,lh-4,'#1b3437',6,false)
 txt(num(t.i),p+24,y+8,v?25:20,sel===t.i?A:M,true,true)
 txt(t.name.split(" @")[0],p+73,y+8,v?27:21,isFinite(t.peak)?W:pal[3],true,false,start-p-92)
 for(let x=start;x<end-4;x+=v?10:8){let z=lo+(x-start)/(end-start)*(hi-lo)
 box(x,y-bar/2,v?7:6,bar,x<pos(t.peak)?color(z):'#2b363e',1,false)}
 if(isFinite(t.peak)){g.shadowColor=col;g.shadowBlur=7;box(pos(t.peak)-2,y-bar/2-4,4,bar+8,col,1,false);g.shadowBlur=0}
 txt(fmt(t.peak),p+bw-23,y+9,v?30:24,col,true,true,135,'right')
 })
 line(pos(0),top+(v?103:90),pos(0),bottom-16,'#e1ebee')
 let x=v?p:p+bw+22,y=v?bottom+20:top,b=v?tw:w-p-x,H=v?276:bottom-top
 box(x,y,b,H);let t=T[sel]
 if(!detail){
 txt('Diagnóstico técnico',x+26,y+47,v?33:29,W,true)
 let q=priorities().slice(0,v?2:3)
 q.forEach((r,i)=>{
 let yy=y+(v?97:105)+i*(v?100:153);line(x+25,yy-33,x+b-25,yy-33)
 txt(num(r.i)+'  /  '+r.name.split(' @')[0],x+26,yy,v?26:23,alerta(r)?color(r.peak):A,true,false,b-180);txt(fmt(r.peak),x+b-25,yy,v?26:23,M,true,true,135,'right')
 let a=advice(r);if(!r.i&&master<0&&master>-3)a="Margen de "+fmt(-master)+" dB. Para llegar a 3 dB, probá bajar "+(master+3).toFixed(2)+" dB al final. Verificá si SoundID debe quedar fuera del render.";if(v&&r.i===0&&isFinite(master))a=master>0?'Revisá la salida antes de exportar.':('Margen observado de '+fmt(-master)+' dB. Verificá el render completo.')
 para(a,x+26,yy+(v?31:34),b-56,v?23:21,v?2:4,W)
 })
 }else{
 txt(id(t),x+26,y+46,28,A,true,false,b-55);txt('Fader '+fmt(t.db)+' dB   /   Pan '+pct(t.pan)+'   /   '+(t.mute?'Mute':'Activo'),x+27,y+90,22,W,false,true,b-50)
 para(chain(t),x+27,y+136,b-54,21,v?2:5);para(advice(t),x+27,y+(v?213:312),b-54,22,v?2:7,W)
 }
 let hy=v?y+H+20:bottom+20,hh=h-hy-(v?114:73),s=detail?t:T[0]
 box(p,hy,tw,hh);txt('Historial  /  '+s.name,p+26,hy+41,v?28:25,W,true,false,tw*.58)
 txt(F.length+' consultas  ·  '+rate+'/s',w-p-25,hy+41,v?22:20,M,false,true,tw*.42,'right')
 let ax=p+88,ex=w-p-38,ay=hy+61,ey=hy+hh-40
 for(let z of [0,-18,-36]){let yy=ay+(ey-ay)*(-z/36);line(ax,yy,ex,yy);txt(z,ax-14,yy+6,18,M,false,true,61,'right')}
 for(let i=0;i<=6;i++)txt(i*5+' s',ax+i*(ex-ax)/6,ey+26,18,M,false,true,65,'center')
 g.beginPath();for(let [tm,z] of s.hist)g.lineTo(ax+tm/30*(ex-ax),ay+(ey-ay)*Math.max(0,Math.min(1,-z/36)))
 g.strokeStyle=A;g.lineWidth=2;g.stroke();g.lineWidth=1;g.lineTo(ex,ey);g.lineTo(ax,ey);g.closePath();let grad=g.createLinearGradient(0,ay,0,ey);grad.addColorStop(0,'#00ffd53a');grad.addColorStop(1,'#00ffd504');g.fillStyle=grad;g.fill()
 let foot='Captura histórica   /   Inserts estimados   /   Sin medición de True Peak ni LUFS'
 txt(foot,p,h-(v?66:29),v?23:19,M,false,false,v?tw:1050)
 txt('Aviso ≥ '+av()+'   ·   Crítico > '+cr()+' dBFS   ·   Gris sin señal',w-p,h-29,v?22:19,M,false,true,tw,'right')
}
function draw(){
 paint($('view'),innerWidth<780);$('page').textContent=(pg+1)+' / '+pages;$('prev').disabled=!pg;$('next').disabled=pg+1>=pages;$('mode').textContent=detail?'Vista general':'Vista detallada';$('pick').value=sel;$('name').textContent=id(T[sel]);$('detail').textContent=info(T[sel]).split('\n').slice(1).join('\n')
}
function select(i){sel=i;detail=true;draw()}
$('view').onclick=e=>{let r=e.target.getBoundingClientRect(),y=(e.clientY-r.top)*e.target.height/r.height;if(innerWidth>=780&&(e.clientX-r.left)/r.width>.646)return;let hit=hits.find(a=>y>=a[0]&&y<a[1]);if(hit)select(hit[2])}
$('pick').onchange=e=>select(+e.target.value)
$('mode').onclick=()=>{detail=!detail;draw()}
$('prev').onclick=()=>{pg--;draw()};$('next').onclick=()=>{pg++;draw()}
for(let k of ['filter','sort','warn','crit'])$(k).onchange=()=>{pg=0;$('crit').value=Math.min(0,Math.max(-59,cr()));$('warn').value=Math.min(cr(),Math.max(-59,av()));draw()}
function colors(){$('colors').innerHTML='';['Normal','Aviso','Crítico','Sin señal'].forEach((n,i)=>{let l=document.createElement('label');l.textContent=n+' ';let a=document.createElement('input');a.type='color';a.value=pal[i];a.oninput=()=>{pal[i]=a.value;draw()};l.append(a);$('colors').append(l)})}
$('reset').onclick=()=>{pal=defaults.slice();$('warn').value=-3;$('crit').value=0;colors();draw()}
$('save').onclick=()=>{let a=document.createElement('a');a.download='BUHO_MIX_REPORT.png';a.href=$('view').toDataURL();a.click()}
onresize=draw;colors();draw()
</script></html>
