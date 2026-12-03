(function(){
var D=window.TRFC, US="Thurnby Rangers";
var MON=["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"], DAY=["Sun","Mon","Tue","Wed","Thu","Fri","Sat","Sun"];
function dt(d,t){return new Date(d+"T"+t+":00Z")} // winter fixtures: UK time = GMT
function parts(d){var x=new Date(d+"T12:00:00Z");return{day:x.getUTCDate(),mon:MON[x.getUTCMonth()],wd:DAY[x.getUTCDay()]}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function res(r){var h=r[3]===US,us=h?r[5]:r[6],th=h?r[6]:r[5];return{home:h,us:us,them:th,opp:h?r[4]:r[3],o:us>th?"W":us<th?"L":"D"}}
function initials(n){return n.split(/\s|&/).filter(Boolean).slice(0,2).map(function(w){return w[0]}).join("").toUpperCase()}
function crest(name){return name===US?'<div class="badge-s"><img src="assets/badge-128.webp" alt="" width="46" height="46"></div>':'<div class="badge-s">'+esc(initials(name))+'</div>'}
var now=new Date();
var upcoming=D.fixtures.filter(function(f){return dt(f[0],f[1])>now});
var next=upcoming[0];
var past=D.results.slice();

function renderNext(el){
  if(!el)return;
  if(!next){el.innerHTML='<span class="tag g">Season break</span><p style="margin-top:12px">No further fixtures listed yet. Check back soon.</p>';return}
  var p=parts(next[0]),home=next[3]===US,opp=home?next[4]:next[3];
  el.innerHTML='<span class="tag g">Next match</span> <span class="tag o">'+esc(next[2])+'</span>'+
  '<div class="vs"><div>'+crest(next[3])+'<div class="tm">'+esc(next[3])+'</div></div><div class="mid sm">VS</div><div>'+crest(next[4])+'<div class="tm">'+esc(next[4])+'</div></div></div>'+
  '<div class="meta"><span><b>'+p.wd+' '+p.day+' '+p.mon+'</b></span><span>KO <b>'+next[1]+'</b></span><span>'+(home?'<b>Home</b>':'<b>Away</b>')+'</span></div>'+
  '<div class="meta" style="margin-top:4px"><span>'+esc(next[5])+'</span></div>'+
  '<div class="count" aria-live="off"><div><b id="cd">0</b><small>Days</small></div><div><b id="ch">0</b><small>Hrs</small></div><div><b id="cm">0</b><small>Min</small></div></div>';
  function tick(){var ms=dt(next[0],next[1])-new Date();if(ms<0)ms=0;var m=Math.floor(ms/6e4);document.getElementById("cd").textContent=Math.floor(m/1440);document.getElementById("ch").textContent=Math.floor(m%1440/60);document.getElementById("cm").textContent=m%60}
  tick();setInterval(tick,30000);
}
function renderLast(el){
  if(!el)return;var r=past[0],x=res(r),p=parts(r[0]);
  el.innerHTML='<span class="tag">Last result</span> <span class="tag o">'+esc(r[2])+'</span>'+
  '<div class="vs"><div>'+crest(r[3])+'<div class="tm">'+esc(r[3])+'</div></div><div class="mid">'+r[5]+' - '+r[6]+'</div><div>'+crest(r[4])+'<div class="tm">'+esc(r[4])+'</div></div></div>'+
  '<div class="meta"><span><b>'+p.wd+' '+p.day+' '+p.mon+'</b></span><span>'+(x.o==="W"?'<b>Win</b>':x.o==="L"?'<b>Defeat</b>':'<b>Draw</b>')+'</span><span>'+(x.home?'Home':'Away')+'</span></div>'+
  '<div class="form"><span>Form</span>'+past.slice(0,5).reverse().map(function(q){var o=res(q).o;return'<span class="dot '+o+'">'+o+'</span>'}).join("")+'<span>oldest to newest</span></div>';
}
function renderStats(el){
  if(!el)return;var lg=past.filter(function(r){return r[2]==="League"}).map(res);
  var w=lg.filter(function(x){return x.o==="W"}).length,d=lg.filter(function(x){return x.o==="D"}).length,l=lg.filter(function(x){return x.o==="L"}).length;
  var top=D.squad.slice().sort(function(a,b){return b.g-a.g})[0];
  el.innerHTML=[[lg.length,"League played"],[w,"Won"],[d,"Drawn"],[l,"Lost"]].map(function(a){return'<div class="stat"><b>'+a[0]+'</b><span>'+a[1]+'</span></div>'}).join("");
}
function renderSquad(el){
  if(!el)return;el.innerHTML=D.squad.map(function(p){return'<div class="pl"><b>'+esc(p.n)+'</b><small>'+p.a+' app'+(p.a===1?'':'s')+'</small>'+(p.g?'<span class="g">'+p.g+' goal'+(p.g===1?'':'s')+'</span>':'')+'</div>'}).join("")
}
function matchRow(f,r,isNext){
  var p=parts(f[0]),cls="U",right='<small>'+(f[3]===US?'HOME':'AWAY')+'</small>'+f[1],sub=esc(f[5]||"");
  if(r){var x=res(r);cls=x.o;right='<small>'+(x.o==="W"?"WIN":x.o==="L"?"LOSS":"DRAW")+'</small>'+r[5]+' - '+r[6];sub=esc(r[2])+' &middot; '+(x.home?'Home':'Away')}
  else if(dt(f[0],f[1])<now){right='<small>RESULT</small>TBC';sub='Not yet on FA Full-Time (read '+D.asOf+')'}
  else sub=esc(f[2])+' &middot; '+sub;
  var t=f[3]===US?'<span>'+esc(f[3])+'</span> <span class="o">v</span> '+esc(f[4]):esc(f[3])+' <span class="o">v</span> <span>'+esc(f[4])+'</span>';
  return'<div class="m '+cls+(isNext?' nx':'')+'"><div class="d">'+p.day+'<small>'+p.mon+'</small></div><div><div class="t">'+t+'</div><div class="s">'+sub+'</div></div><div class="r">'+right+'</div></div>'
}
function renderFix(){
  var L=document.getElementById("fixlist");if(!L)return;
  var view="up";
  function draw(){
    var h="";
    if(view==="up"){
      var rows=D.fixtures.filter(function(f){return dt(f[0],f[1])<=now}).map(function(f){return matchRow(f,null,false)}).slice(-1);
      h=rows.join("")+D.fixtures.filter(function(f){return dt(f[0],f[1])>now}).map(function(f){return matchRow(f,null,next&&f===next)}).join("");
    }else h=past.map(function(r){return matchRow([r[0],r[1],r[2],r[3],r[4]],r,false)}).join("");
    L.innerHTML=h;
  }
  document.querySelectorAll(".seg button").forEach(function(b){b.addEventListener("click",function(){view=b.dataset.v;document.querySelectorAll(".seg button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});draw()})});
  draw();
}
renderNext(document.getElementById("next"));renderLast(document.getElementById("last"));renderStats(document.getElementById("stats"));renderSquad(document.getElementById("squad"));renderFix();
var f=document.getElementById("cf");if(f)f.addEventListener("submit",function(e){e.preventDefault();document.getElementById("cok").hidden=false;f.reset()});
})();
(function(){var c=document.querySelectorAll(".clip");if(!("IntersectionObserver" in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.remove("pre");io.unobserve(e.target)}})},{threshold:.1});
c.forEach(function(x){if(x.getBoundingClientRect().top>innerHeight){x.classList.add("pre");io.observe(x)}})})();
