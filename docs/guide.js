'use strict';
(() => {
const $=id=>document.getElementById(id);
const svg=(parent,name,attrs={},label='')=>{
 const el=document.createElementNS('http://www.w3.org/2000/svg',name);
 for (const [k,v] of Object.entries(attrs)) el.setAttribute(k,v);
 if(label)el.textContent=label;
 parent.appendChild(el);return el;
};
const song=$('audio'), data=concertData, FPS=24;
const format=(template,values)=>template.replace(/\{(\w+)\}/g,(_,key)=>values[key]);
let modelIndex=0, selected=1, lastAudible=100;
const times=[3.48, 10.08, 30.03, 33.65, 68.54, 82.62];
const modelData=[
  {
    "key": "BRASS",
    "at": 3.48,
    "art": "<path fill=\"#e9ac8a\" d=\"M10 54 Q70 40 128 94 L142 116 Q105 98 10 91Z M10 196Q77 205 137 134L143 126 Q82 151 10 158Z\"/><path class=\"metal\" d=\"M120 60Q155 68 192 96H312Q365 94 412 48 M120 184Q155 176 192 148H312Q365 150 412 196\"/><path d=\"M170 119Q207 89 250 119T332 119T410 119\" stroke=\"#b16b29\"/><path class=\"flow\" d=\"M25 121H160\"/><path class=\"flow\" d=\"M216 121H292\"/><path class=\"flow\" d=\"M377 131H320\"/><path class=\"back\" d=\"M334 161Q237 220 151 152\"/><text x=\"20\" y=\"37\">{}</text><text x=\"193\" y=\"66\">{}</text><text x=\"356\" y=\"28\">{}</text><text x=\"12\" y=\"144\">{}</text><text x=\"191\" y=\"224\">{}</text>"
  },
  {
    "key": "WOODWINDS",
    "at": 33.65,
    "art": "<path d=\"M193 54H234L197 67V77H416M251 54H416M195 136H417M196 209H416\" stroke-width=\"5\"/><path d=\"M147 41Q191 35 213 49T259 46\" stroke=\"#178477\" stroke-width=\"6\"/><path d=\"M145 121Q205 102 256 114H417M150 185Q235 170 263 181H417M150 193Q193 195 251 209\" stroke=\"#b07130\" stroke-width=\"5\"/><path class=\"flow\" d=\"M147 128H234\"/><path class=\"flow\" d=\"M153 189H249\"/><g class=\"waves\"><path d=\"M274 66q15 -17 30 0t30 0t30 0t30 0M274 124q15 -17 30 0t30 0t30 0t30 0M274 195q15 -17 30 0t30 0t30 0t30 0\"/></g><text x=\"4\" y=\"55\">{}</text><text x=\"4\" y=\"126\">{}</text><text x=\"4\" y=\"198\">{}</text><text x=\"190\" y=\"22\">{}</text>"
  },
  {
    "key": "BOWED STRINGS",
    "at": 68.54,
    "art": "<path d=\"M17 169Q219 122 420 169L416 202Q209 235 20 202Z\" fill=\"#ce824f\" opacity=\".47\"/><path d=\"M18 169Q220 122 420 169\"/><path d=\"M293 150L303 85H323L340 151H324L315 123L308 151Z\" fill=\"#c68d44\"/><path stroke-width=\"3\" d=\"M20 90H396M42 90L192 65L312 90\"/><path d=\"M164 18L215 101M187 17L235 95\" stroke=\"#87471c\" stroke-width=\"7\"/><path class=\"flow\" d=\"M132 21L167 81\"/><path class=\"flow\" d=\"M286 95V141\"/><path class=\"back\" d=\"M353 147V91\"/><path class=\"waves\" d=\"M75 183Q105 153 135 183T195 183T255 183T315 183T375 183\"/><text x=\"25\" y=\"78\">{}</text><text x=\"28\" y=\"34\">{}</text><text x=\"308\" y=\"74\">{}</text><text x=\"202\" y=\"237\">{}</text>"
  },
  {
    "key": "PIZZICATO",
    "at": 33.65,
    "art": "<path d=\"M40 97H400M40 191H400\" stroke-dasharray=\"4 5\" opacity=\".4\"/><path d=\"M40 97L124 38L400 97\" stroke=\"#b0692b\" stroke-width=\"3\"/><path d=\"M40 191L72 169L176 169L400 191\" stroke=\"#247768\" stroke-width=\"3\"/><g fill=\"#173a32\"><circle cx=\"40\" cy=\"97\" r=\"5\"/><circle cx=\"400\" cy=\"97\" r=\"5\"/><circle cx=\"40\" cy=\"191\" r=\"5\"/><circle cx=\"400\" cy=\"191\" r=\"5\"/></g><circle cx=\"124\" cy=\"38\" r=\"5\" fill=\"#aa521c\"/><path class=\"flow\" d=\"M115 153H56\"/><path class=\"flow\" d=\"M135 153H195\"/><path d=\"M124 56V142\" stroke-dasharray=\"2 7\" opacity=\".4\"/><text x=\"139\" y=\"35\">{}</text><text x=\"65\" y=\"122\">{}</text><text x=\"65\" y=\"227\">{}</text>"
  },
  {
    "key": "CONCERT HALL",
    "at": 82.62,
    "art": "<path d=\"M20 205V36H420V205Z\" fill=\"#e5e3d5\"/><path d=\"M82 156L207 36L352 165\" stroke=\"#ae621f\" stroke-width=\"3\"/><path d=\"M82 156L352 165\" stroke=\"#0e796a\" stroke-width=\"3\"/><path d=\"M82 156L20 95L128 36L420 110L352 165\" stroke=\"#5b7b80\" stroke-dasharray=\"6 5\"/><circle cx=\"82\" cy=\"156\" r=\"8\" fill=\"#154539\"/><circle cx=\"352\" cy=\"165\" r=\"8\" fill=\"#154539\"/><text x=\"60\" y=\"191\">{}</text><text x=\"334\" y=\"191\">{}</text><text x=\"165\" y=\"149\">{}</text><text x=\"151\" y=\"25\">{}</text><text x=\"254\" y=\"94\">{}</text>"
  }
];
function mount(){
const L=JSON.parse($('words').textContent);
const {family,scenes}=L;
const chapters=times.map((at,index)=>[at,L.chapters[index]]);
const kind=k=>['vn','v2','va','vc','cb'].includes(k)?'strings':['tp','tb','hn','tu'].includes(k)?'brasses':'woods';
const chairs=data.seats.map(([id,k,x,y])=>{
 const token=svg($('dots'),'g',{class:'seat '+kind(k),transform:'translate('+x+' '+(y+4)+')'});
 svg(token,'title',{},format(L.player,{instrument:family[k],n:Number(id.slice(-2))}));
 svg(token,'circle',{r:8.7});
 svg(token,'path',{class:'diamond',d:'M0 -6L5 0 0 6 -5 0Z'});
 return {token,k,voice:kind(k)};
});


const timeStr=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');
const clamp=(x,l,r)=>Math.min(r,Math.max(l,x));
const volumeControl=$('volume');

function showVolume(){
 const level=song.muted?0:Math.round(song.volume*100);
 if(level>0)lastAudible=level;
 volumeControl.value=level;
 volumeControl.style.setProperty('--level',level+'%');
 volumeControl.setAttribute('aria-valuetext',level+'%');
 $('volumeReadout').value=level+'%';
 $('quieter').disabled=level===0;
 $('louder').disabled=level===100;
 const label=level?L.mute:L.unmute;
 $('mute').title=label;
 $('mute').setAttribute('aria-label',label);
 $('soundWaves').setAttribute('d',level===0?'M16 9l6 6m0-6-6 6':level<=50?'M16 9q3 3 0 6':'M16 9q3 3 0 6M19 6q5 6 0 12');
}
function setLevel(value){
 const level=clamp(value,0,100);
 if(level===0){
  song.muted=true;
 }else{
  try{song.volume=level/100}catch{ /* Some devices reserve level control for hardware buttons. */ }
  const accepted=Math.round(song.volume*100)===level;
  $('volumeHint').hidden=accepted;
  if(accepted)song.muted=false;
 }
 showVolume();
}
volumeControl.oninput=()=>setLevel(volumeControl.valueAsNumber);
$('quieter').onclick=()=>setLevel(volumeControl.valueAsNumber-5);
$('louder').onclick=()=>setLevel(volumeControl.valueAsNumber+5);
$('mute').onclick=()=>setLevel(volumeControl.valueAsNumber?0:lastAudible);
song.onvolumechange=showVolume;
showVolume();
function lastIndexAt(list,t,point=x=>x) {
 let lo=0,hi=list.length;
 while(lo<hi){const m=(lo+hi)>>1;if(point(list[m])<=t)lo=m+1;else hi=m}
 return lo-1;
}
function button(target,html,click){
 const b=document.createElement('button');b.type='button';b.innerHTML=html;b.onclick=click;$(target).appendChild(b);return b
}
const cueButtons=chapters.map(([at,title])=>button('cues','<span>▶ '+timeStr(at)+'</span>'+title,()=>jump(at)));
const beats=data.meters.map((_,i)=>data.meters.slice(0,i).reduce((a,b)=>a+b,0));
const wavePath=data.wave.map((v,i)=>'M'+(i*2.4+1.2).toFixed(1)+' '+(24-Math.max(.9,v*.23)).toFixed(1)+'v'+Math.max(1.8,v*.46).toFixed(1)).join('');
$('wave').setAttribute('d',wavePath);
$('played').setAttribute('d',wavePath);
let last=-1,animation=0;
function render(t,force){
 const length=song.duration||90.154,frame=clamp(Math.round(t*FPS),0,2163);
 if(frame===last&&!force)return;
 last=frame;
 const state=data.frames[Math.max(0,lastIndexAt(data.frames,frame,r=>r[0]))];
 const [,bar,beat,bpm,dB,players]=state;
 const pre=frame<83,tail=frame>=2092,live=!pre&&!tail;
 const count={strings:0,woods:0,brasses:0},names=new Set();
 chairs.forEach(({token,k,voice},i)=>{
  const on=players[i]!=='0';
  if(on){names.add(family[k]);count[voice]++}
  token.classList.toggle('playing',on);token.classList.toggle('vibrating',players[i]==='2');
 });
 $('active').textContent=count.strings+count.woods+count.brasses;
 $('nString').textContent=count.strings;$('nWood').textContent=count.woods;$('nBrass').textContent=count.brasses;
 $('voices').textContent=pre?L.silence:names.size?[...names].join(L.separator):tail?L.fade:L.rest;
 $('barpos').textContent=live?format(L.position,{bar,beat,meter:data.meters[bar-1]}):pre?L.before:L.after;
 let title=pre?L.waiting:tail?L.decay:scenes[bar-1];
 if(live&&bar===10)title=format(L.pluck,{n:lastIndexAt(data.pluck,frame)+1});
 $('phrase').textContent=title;
 $('tempo').textContent=live?bpm.toFixed(1):'—';
 $('db').textContent=live?((dB>0?'+':'')+dB.toFixed(1)):'—';
 if($('beatdots').dataset.key!==bar+' '+beat+' '+live){
   $('beatdots').innerHTML=live?Array.from({length:data.meters[bar-1]},(_,i)=>'<span class="'+(i===beat-1?'here':'')+'"></span>').join(''):'';
   $('beatdots').dataset.key=bar+' '+beat+' '+live;
 }
 const idx=beats[bar-1]+beat-1,a=data.clock[idx],b=data.clock[idx+1];
 const angle=live?15+36*Math.cos(2*Math.PI*clamp((t-a)/(b-a),0,1)):-10;
 $('baton').setAttribute('transform','rotate('+angle+' 16 1)');
 const cur=lastIndexAt(chapters,t+.025,c=>c[0]);
 cueButtons.forEach((btn,j)=>btn.classList.toggle('current',j===cur));
 $('elapsed').textContent=timeStr(t);$('duration').textContent=timeStr(length);
 const f=1008*clamp(t/length,0,1);
 $('cursor').setAttribute('transform','translate('+f+' 0)');$('cover').setAttribute('width',f);
 $('seek').value=t;$('seek').setAttribute('aria-valuetext',timeStr(t)+' / '+timeStr(length));
}
function tick(){render(song.currentTime);if(!song.paused)animation=requestAnimationFrame(tick)}
function sync(){
 const paused=song.paused;
 $('play').setAttribute('aria-label',paused?L.play:L.pause);
 $('playGlyph').setAttribute('d',paused?'M7 4L21 12 7 20Z':'M5 4H10V20H5ZM14 4H19V20H14Z');
 cancelAnimationFrame(animation);render(song.currentTime,true);if(!paused)animation=requestAnimationFrame(tick);
}
async function start(){try{await song.play();$('issue').hidden=true}catch(e){if(e.name!=='AbortError')$('issue').hidden=false}}
function jump(t,show=false){
 song.currentTime=Math.max(0,t-.25);render(song.currentTime,true);start();
 if(show)$('listen').scrollIntoView({block:'start'});
}
$('play').onclick=()=>{if(song.paused)start();else song.pause()};
$('replay').onclick=()=>jump(0);
$('trumpet').onclick=()=>jump(3.48,true);
$('seek').oninput=e=>{const t=Number(e.target.value);song.currentTime=t;render(t,true)};
song.onloadedmetadata=()=>{$('seek').max=song.duration;render(song.currentTime,true)};
if(song.readyState>=1)song.onloadedmetadata();
song.onplay=song.onpause=song.onended=sync;
song.onseeked=()=>render(song.currentTime,true);
song.onerror=()=>{$('issue').hidden=false};
if(song.error)$('issue').hidden=false;
document.querySelector('.gs').onclick=()=>song.pause();
sync();

// Bar widths are in seconds. The guide log uses the nearest 24 fps film frame.
const ruler=$('ruler');
[0,1,23].forEach((bar,i)=>{
 const y=14+45*i,offset=beats[bar],x=73,scale=67;
 svg(ruler,'text',{x:1,y:y+17,fill:'#435953','font-size':13},format(L.bar,{bar:bar+1}));
 for(let j=0;j<data.meters[bar];j++){
   const left=x+(data.clock[offset+j]-data.clock[offset])*scale;
   const w=(data.clock[offset+j+1]-data.clock[offset+j])*scale;
   const color=bar===23?'#a85c2a':'#1a5a51';
   svg(ruler,'rect',{x:left,y,width:w-2,height:25,rx:3,fill:color,opacity:j%2?.84:1});
   svg(ruler,'text',{x:left+w/2-1,y:y+17,'text-anchor':'middle','font-size':13,fill:'white'},j+1);
 }
});
const models=modelData.map(({art,...spec},i)=>{
 const m=L.models[i];
 let n=0;
 return {...spec,...m,art:art.replace(/\{\}/g,()=>m.labels[n++])};
});
const buttons=models.map((m,i)=>button('tabs',m.name,()=>showModel(i)));
function showModel(i){
 modelIndex=i;
 const m=models[i];
 buttons.forEach((b,n)=>b.setAttribute('aria-pressed',n===i));
 $('lessonTitle').textContent=m.title;
 $('figid').textContent=(document.documentElement.lang==='zh-CN'?'图 ':'FIG. ')+'0'+(i+1)+'　'+m.key;
 $('diagram').setAttribute('aria-label',format(L.diagram,m));
 $('diagram').innerHTML='<defs><marker id="to" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#147066"/></marker><marker id="return" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#a0562d"/></marker></defs><g fill="none" stroke="#173a32" stroke-width="2" stroke-linejoin="round">'+m.art+'</g>';
 $('engineRate').textContent=m.rate;$('rateNote').textContent=m.foot;
 $('lessonBody').innerHTML=m.text.map(t=>'<p>'+t+'</p>').join('');
 $('hear').textContent='▶　'+timeStr(m.at)+'　'+format(L.hear,m);
 $('hear').onclick=()=>jump(m.at,true);
}
showModel(modelIndex);


const tips=data.peaks.map(([f,d],i)=>button('peaks',i?format(L.harmonic,{n:i+1}):L.fundamental,()=>{selected=i;drawSpectrum()}));
function drawSpectrum(){
 const el=$('fft'),w=el.clientWidth,h=el.clientHeight;
 if(!w||!h)return;
 el.setAttribute('viewBox','0 0 '+w+' '+h);el.replaceChildren();
 const left=38,right=w-14,top=38,bottom=h-26;
 const X=f=>left+(right-left)*f/3000,Y=d=>top-(bottom-top)*d/64;
 const txt=(x,y,label,anchor='middle',fill='#486059')=>svg(el,'text',{x,y,'text-anchor':anchor,fill,'font-size':12,'font-family':'Consolas,monospace'},label);
 for (let j=0;j<=60;j+=20){
  const y=Y(-j);
  svg(el,'line',{x1:left,x2:right,y1:y,y2:y,stroke:'#d4dacf'});
  txt(left-6,y+4,String(-j),'end');
 }
 txt(9,17,'dB','start');
 for(let f=0;f<3000;f+=w<550?1000:500)txt(X(f),h-6,String(f));
 txt(right,h-6,'3000 Hz','end');
 const trace=data.spectrum.map((d,i)=>(i?'L':'M')+X(5*i+2.5).toFixed(1)+' '+Y(d).toFixed(1)).join('');
 svg(el,'path',{d:trace+' L'+right+' '+bottom+'H'+left+'Z',fill:'#dbe9df'});
 svg(el,'path',{d:trace,stroke:'#1c6059','stroke-width':1.65,fill:'none'});
 const [f,db]=data.peaks[selected];
 svg(el,'line',{x1:X(f),x2:X(f),y1:Y(db),y2:bottom,stroke:'#ac521e','stroke-width':1.7,'stroke-dasharray':'5 3'});
 data.peaks.forEach(([p,d],i)=>{
  svg(el,'circle',{cx:X(p),cy:Y(d),r:i===selected?5:3.5,fill:i===selected?'#ac521e':'#215850'});
  if(i===selected||(w>=640&&i<2))txt(clamp(X(p),left+26,right-30),Y(d)-12,p.toFixed(1)+' Hz','middle',i===selected?'#9c401c':'#184739');
 });
 tips.forEach((b,i)=>b.setAttribute('aria-pressed',i===selected));
 $('peakInfo').textContent=tips[selected].textContent+'　'+f.toFixed(1)+' Hz　'+db.toFixed(1)+' dB';
}
drawSpectrum();
const observer=new ResizeObserver(drawSpectrum);
observer.observe($('fft'));
return ()=>{observer.disconnect();cancelAnimationFrame(animation)};
}
// Keep a single audio element alive while changing the text around it.
// Each language is a complete HTML page, so ordinary links also work on their own.
const pages=new Map();
const bundle=$('translations');
const offline=bundle?JSON.parse(bundle.textContent):null;
let request=0;
let dispose=mount();

async function selectLanguage(link,push){
 const current=++request;
 const lang=link.hreflang;
 if(lang===document.documentElement.lang)return;
 const url=new URL(link.href);
 url.hash=location.hash;
 try{
  if(!pages.has(lang)){
   if(offline)pages.set(lang,offline[lang]);
   else{
    const response=await fetch(link.href);
    if(!response.ok)throw Error('Unavailable translation');
    pages.set(lang,await response.text());
   }
  }
  if(current!==request)return;
  const page=new DOMParser().parseFromString(pages.get(lang),'text/html');
  const replace=['header','main','footer','meta[name=description]','link[rel=canonical]'];
  if(page.documentElement.lang!==lang||!page.querySelector('#words')||
    !replace.every(s=>page.querySelector(s)))throw Error('Invalid translation');
  const details=Array.from(document.querySelectorAll('main details'),d=>d.open);
  const hint=$('volumeHint').hidden;
  const error=$('issue').hidden;
  const hadFocus=document.activeElement===link;
  dispose();
  for(const s of replace)document.querySelector(s).replaceWith(page.querySelector(s));
  document.documentElement.lang=lang;
  document.title=page.title;
  document.querySelectorAll('main details').forEach((d,i)=>{d.open=details[i]});
  $('volumeHint').hidden=hint;
  $('issue').hidden=error;
  if(push&&!offline)history.pushState({lang},'',url);
  dispose=mount();
  if(hadFocus)document.querySelector('.languages [aria-current]').focus({preventScroll:true});
 }catch{
  if(current===request&&!offline)location.replace(url);
 }
}
document.addEventListener('click',event=>{
 const link=event.target.closest('.languages a');
 if(!link||event.defaultPrevented||event.button!==0||event.metaKey||event.altKey||event.ctrlKey||event.shiftKey)return;
 event.preventDefault();
 selectLanguage(link,true);
});
window.addEventListener('popstate',()=>{
 const path=location.pathname.replace(/\.html$/,'');
 const link=Array.from(document.querySelectorAll('.languages a')).find(a=>a.pathname===path);
 if(link)selectLanguage(link,false);
});

})();
