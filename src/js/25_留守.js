// ===== 留守のあいだの成果（とじている あいだも 仲間が がんばる。最大 8時間） =====
// 直近の 出撃の「1分あたりの 成果」（SV.idleAvg）を もとに、留守1時間あたり IDLE_MPH 分ぶんの 経験値・ゴールド・JPを わたす
const IDLE_MAX_H=8,IDLE_MPH=4,IDLE_MIN_MS=10*60000;
function idleNote(xp,gold,sec){if(!(sec>=20))return;const m=sec/60,x=xp/m,g=gold/m,A=SV.idleAvg;SV.idleAvg=A&&A.pm?{pm:1,xp:Math.round(A.xp*.7+x*.3),gold:Math.round(A.gold*.7+g*.3)}:{pm:1,xp:Math.round(x),gold:Math.round(g)}}
function grantIdle(ms){const A=SV.idleAvg;if(ms<IDLE_MIN_MS||!A||!A.pm||!((SV.clear[0]||0)>=1))return null;
 const h=Math.min(IDLE_MAX_H,ms/3600000),n=h*IDLE_MPH,F=flags(),xp=Math.round(A.xp*n),gold=Math.round(A.gold*n);if(xp<1&&gold<1)return null;
 const lv0=SV.lv;SV.exp+=xp;while(SV.exp>=metaNeed(SV.lv)){SV.exp-=metaNeed(SV.lv);SV.lv++}SV.gold+=gold;
 const J=SV.jobs[SV.job],jl0=J.lv,jp=Math.round(xp*F.jobXp);J.exp+=jp;while(J.lv<JOB_MAX&&J.exp>=jobNeed(J.lv)){J.exp-=jobNeed(J.lv);J.lv++}
 const al=[];SV.party.filter(k=>SV.allies[k]).slice(0,allySlots()).forEach(k=>{const B=SV.allies[k],b0=B.lv;B.exp+=Math.round(xp*.5*F.allyXp);while(B.lv<allyCap(B)&&B.exp>=allyNeed(B.lv)){B.exp-=allyNeed(B.lv);B.lv++}if(B.lv>=allyCap(B))B.exp=0;if(B.lv>b0)al.push(allyName(k)+' Lv'+B.lv)});
 return{h,xp,gold,jp,rank:SV.lv-lv0,job:J.lv-jl0,al}}
function showIdle(r){const hh=Math.floor(r.h),mm=Math.round((r.h-hh)*60);try{sfx.hira()}catch(_){}
 modal('<h2 style="text-align:center">おかえりなさい！</h2><p style="text-align:center">'+(hh?hh+'時間':'')+mm+'分の あいだ、仲間たちが がんばっていた。</p>'+
  '<div class="stats"><div><span>経験値</span>+'+r.xp.toLocaleString()+'</div><div><span>ゴールド</span>+'+r.gold.toLocaleString()+'G</div><div><span>JP（'+JOBS[SV.job].n+'）</span>+'+r.jp.toLocaleString()+'</div>'+(r.rank?'<div><span>勇者ランク</span>+'+r.rank+'</div>':'')+(r.job?'<div><span>ジョブLv</span>+'+r.job+'</div>':'')+'</div>'+
  (r.al.length?'<p class="hint">レベルアップした 仲間：'+r.al.join('・')+'</p>':'')+
  '<p class="hint" style="text-align:center">ゲームを とじている あいだも、最大 '+IDLE_MAX_H+'時間ぶん 成果が たまる（さいきんの 出撃の 成果を もとに 計算）。</p><div class="opts"><button class="btn primary" data-m="ok">うけとる</button></div>',()=>{mbox.onclick=e=>{if(e.target.closest('[data-m]')){closeModal();renderCamp()}}})}
let idlePend=null,idleHid=null;document.addEventListener('visibilitychange',()=>{if(document.hidden)idleHid=Date.now()});
function checkIdle(last0){const now=Date.now(),last=last0!=null?last0:(SV.lastActive||0);SV.lastActive=now;if(!last)return;const r=grantIdle(now-last);if(!r)return;save();track('idle','留守の 成果を はじめて 受け取る');if(r.h>=IDLE_MAX_H)track('idle8','留守の 成果 8時間ぶん');idlePend=r;idleFlush()}
function idleFlush(){if(!idlePend)return;if(!modalEl.hidden||(R&&!R.over)){setTimeout(idleFlush,600);return}const r=idlePend;idlePend=null;showIdle(r)}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!(R&&!R.over))checkIdle(idleHid)});
const idleLast0=SV.lastActive||0;setTimeout(()=>{try{checkIdle(idleLast0)}catch(e){logErr('idle',e)}},0);
