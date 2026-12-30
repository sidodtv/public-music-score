'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const music = $('music'), play = $('play'), seek = $('seek'), volume = $('volume'), mute = $('mute');
  const chairs = [...document.querySelectorAll('#desks > g')];
  const plucks = [...document.querySelectorAll('.marks b')];
  const cues = [...document.querySelectorAll('.cue')];
  const data = concertData;
  const format = t => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2,'0');
  let animation, lastFrame = -1, origin = null;
  const update = () => {
    const t = music.currentTime, duration = music.duration || 90.16;
    $('time').textContent = format(t);
    $('total').textContent = format(duration);
    seek.max = duration;
    seek.value = t;
    seek.setAttribute('aria-valuetext', format(t));
    $('meter').setAttribute('width', Math.min(840,840*t/duration));
    const f = Math.round(t * 24);
    if (f === lastFrame) return;
    lastFrame = f;
    let lo = 0, hi = data.frames.length;
    while (hi-lo > 1) {
      const mid = (hi+lo)>>1;
      if (data.frames[mid][0] <= f) lo = mid;
      else hi = mid;
    }
    const state = data.frames[lo][5];
    let count = 0;
    chairs.forEach((node,i) => {
      node.classList.toggle('on', state[i] !== '0');
      node.classList.toggle('vib', state[i] === '2');
      if (state[i] !== '0') count++;
    });
    $('count').textContent = count;
    plucks.forEach((node,i) => {
      const on = f >= data.pluck[i] && f < (data.pluck[i+1] || 891);
      node.classList.toggle('on', on);
    });
    $('needle').setAttribute('transform','translate('+ Math.min(620,Math.max(0,620*(t-3.5)/(87.118972-3.5))) +' 0)');
  };
  function tick() {
    update();
    if (!music.paused) animation=requestAnimationFrame(tick);
  }
  function controls() {
    const running = !music.paused;
    play.setAttribute('aria-label', running ? play.dataset.pause : play.dataset.play);
    play.querySelector('path').setAttribute('d', running ? 'M6 4H10V20H6ZM14 4H18V20H14Z' : 'M7 4L21 12 7 20Z');
    cues.forEach(c => {
      c.classList.toggle('active', running && origin === c);
      c.querySelector('span').textContent = running && origin===c ? 'Ⅱ' : '▶';
      c.setAttribute('aria-label', (running && origin===c ? play.dataset.pause : play.dataset.play) + ' · ' + c.textContent.slice(1).trim());
    });
    cancelAnimationFrame(animation);
    tick();
  }
  function start() {
    $('failure').hidden = true;
    music.play().catch(e => { if (e.name !== 'AbortError') $('failure').hidden=false; });
  }
  play.onclick = () => music.paused ? start() : music.pause();
  cues.forEach(c => c.onclick = () => {
    if (origin===c && !music.paused) return music.pause();
    origin=c;
    music.currentTime = Number(c.dataset.at);
    start();
    controls();
  });
  music.onplay=controls;
  music.onpause=controls;
  music.onloadedmetadata=update;
  music.onseeked=update;
  music.onended=() => { origin=null; controls(); };
  seek.oninput=() => {
    origin=null;
    music.currentTime = seek.valueAsNumber;
    controls();
  };
  function levels() {
    const silent = music.muted || music.volume === 0;
    volume.value = silent ? 0 : Math.round(100*music.volume);
    volume.setAttribute('aria-valuetext',volume.value+'%');
    mute.setAttribute('aria-label',silent ? mute.dataset.unmute : mute.dataset.mute);
    mute.classList.toggle('off',silent);
  }
  mute.onclick=() => {
    if (music.volume===0) { music.volume=0.7; music.muted=false; }
    else music.muted=!music.muted;
    levels();
  };
  volume.oninput=() => {
    music.muted=volume.valueAsNumber===0;
    try { music.volume=volume.valueAsNumber/100; } catch {}
    levels();
  };
  music.onvolumechange=levels;
  try { music.volume=0.7; } catch {}
  levels();
  controls();
  const stills=[...document.querySelectorAll('[data-still]')];
  stills.forEach(btn => btn.onclick=() => {
    stills.forEach(other => other.setAttribute('aria-pressed', String(btn===other)));
    const image=document.querySelector('.detail');
    image.src=btn.querySelector('img').src;
    image.alt=btn.textContent;
  });
  const details=$('contents'), toc=[...details.querySelectorAll('a')];
  const mobile=matchMedia('(max-width: 860px)');
  const adapt=() => { details.open=!mobile.matches; };
  mobile.addEventListener('change',adapt);
  adapt();
  const chapters=toc.map(a=>document.querySelector(a.hash));
  function track() {
    let at=-1;
    chapters.forEach((s,i) => { if (s.getBoundingClientRect().top<132) at=i; });
    if (innerHeight+scrollY >= document.documentElement.scrollHeight-3) at=chapters.length-1;
    toc.forEach((link,i) => {
      if (at===i) link.setAttribute('aria-current','location');
      else link.removeAttribute('aria-current');
    });
    document.querySelectorAll('.languages a').forEach(a => {a.hash=at<0?'':chapters[at].id;});
  }
  toc.forEach(a=>a.addEventListener('click',()=>{ if(mobile.matches) details.open=false; }));
  window.addEventListener('scroll',track,{passive:true});
  window.addEventListener('resize',track);
  track();
})();
