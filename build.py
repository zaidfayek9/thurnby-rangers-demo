import html
CUR=' aria-current="page"'
NAV=[("index.html","Home","M3 11l9-8 9 8v10a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"),("fixtures.html","Fixtures","M4 5h16v15H4zM4 10h16M9 3v4M15 3v4"),("contact.html","Contact","M12 21s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12zM12 11.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z")]
def page(fn,title,desc,body,scripts=True):
    nav="".join(f'<a href="{h}"{CUR if h==fn else ""}>{l}</a>' for h,l,_ in NAV)
    tab="".join(f'<a href="{h}"{CUR if h==fn else ""}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{p}"/></svg>{l}</a>' for h,l,p in NAV)
    return f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#d9232b">
<link rel="icon" href="assets/favicon.png"><link rel="stylesheet" href="style.css">
<link rel="preload" href="assets/fonts/oswald-700.ttf" as="font" type="font/ttf" crossorigin></head><body>
<div class="demo-bar"><b>Concept demo.</b> Not the official club website. Built as a sample project.</div>
<header class="top"><div class="wrap"><a class="brand" href="index.html"><img src="assets/badge-256.jpg" alt="Thurnby Rangers FC badge" width="42" height="42"><span>Thurnby Rangers<small>FOOTBALL CLUB &middot; LEICESTER</small></span></a><nav class="nav" aria-label="Main">{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><h3>Thurnby Rangers FC</h3><p>Volunteer-led community football club in Leicester. Men's first team in the Everards Brewery Leicestershire Senior League Premier Division (Step 7).</p></div>
<div><h3>Pages</h3><ul><li><a href="index.html">Home</a></li><li><a href="fixtures.html">Fixtures &amp; Results</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h3>Find us</h3><ul><li>Thurnby Rangers Sports Ground</li><li>17 Dakyn Road, Leicester LE5 2ED</li><li><a href="https://www.facebook.com/p/thurnby-rangers-football-club-61575237345259">Club Facebook page</a></li></ul></div>
<p class="fine">Unofficial concept website made as a portfolio sample. It is not run by, or endorsed by, Thurnby Rangers FC. The club name and badge belong to the club. Fixtures and results are copied from the club's page on FA Full-Time (read {{ASOF}}) and may be out of date. Items marked "Sample" are placeholders, not facts.</p></div></footer>
<nav class="tabbar" aria-label="Main">{tab}</nav>
<script src="data.js"></script><script src="app.js"></script></body></html>'''.replace("{ASOF}","3 December 2026")

home='''
<section class="hero" style="padding:0"><div class="wrap"><div><p class="eyebrow">Everards Brewery Leicestershire Senior League &middot; Premier Division</p>
<h1>Thurnby<em>Rangers</em></h1><p class="lead" style="margin:12px 0 16px">Red and green, Dakyn Road. Come down and back the lads.</p>
<div class="btns"><a class="btn" href="fixtures.html">Fixtures &amp; results</a><a class="btn ghost" href="contact.html">Find the ground</a></div>
</div>
<img class="crest" src="assets/badge-256.jpg" alt="Thurnby Rangers FC badge" width="300" height="300"></div></section>
<div class="ticker" aria-hidden="true"><div><span>Match day at Dakyn Road</span><span>Red &amp; green army</span><span>Support your local club</span><span>Step 7 football</span><span>Match day at Dakyn Road</span><span>Red &amp; green army</span><span>Support your local club</span><span>Step 7 football</span></div></div>
<section style="padding-top:20px"><div class="wrap"><div class="grid2"><article class="card next" id="next"><noscript>Enable JavaScript to see the next fixture, or open the <a href="fixtures.html">fixtures page</a>.</noscript></article><article class="card last" id="last"></article></div>
<p class="note">Fixtures and results copied from FA Full-Time, read 3 December 2026. Always check with the club before travelling.</p></div></section>
<section style="padding-top:8px"><div class="wrap"><div class="sec-h"><div><p class="eyebrow">2026/27 so far</p><h2>League record</h2></div><a href="fixtures.html">All results</a></div><div class="stats" id="stats"></div>
<p class="note">League games only, counted from the results listed on FA Full-Time.</p></div></section>
<section style="background:var(--ink2);border-block:1px solid var(--line)"><div class="wrap"><div class="sec-h"><div><p class="eyebrow">Men's first team</p><h2>The squad</h2></div></div><div class="squad" id="squad"></div>
<p class="note">Names, appearances and goals as listed on FA Full-Time for 2026/27 (cup and league). Sorted by goals. Shirt numbers and photos would come from the club.</p></div></section>
<section><div class="wrap"><div class="sec-h"><div><p class="eyebrow">Behind the club</p><h2>Committee</h2></div></div><div class="roles">
<div class="role"><i>CH</i><div><b>Chairman</b><small>Sample: name to be added</small></div></div>
<div class="role"><i>SE</i><div><b>Secretary</b><small>Sample: name to be added</small></div></div>
<div class="role"><i>MG</i><div><b>First team manager</b><small>Sample: name to be added</small></div></div></div>
<p class="note">Placeholders only. The club would supply real names and photos.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-h"><div><p class="eyebrow">Proud partners</p><h2>Sponsors</h2></div></div><div class="spons"><div>Your logo here</div><div>Your logo here</div><div>Your logo here</div><div>Your logo here</div></div>
<p class="note">Sample slots. A club site gives sponsors a proper shop window.</p></div></section>
'''
fix='''
<section class="pagehead" style="padding-bottom:22px"><div class="wrap"><p class="eyebrow">Premier Division &middot; 2026/27</p><h1>Fixtures &amp; results</h1><p>Every match for the first team. Kick-off times are UK time.</p></div></section>
<section style="padding-top:8px"><div class="wrap"><div class="seg" role="group" aria-label="View"><button data-v="up" aria-pressed="true">Fixtures</button><button data-v="res" aria-pressed="false">Results</button></div>
<div class="list" id="fixlist"></div>
<p class="note">Copied from <a href="https://fulltime.thefa.com/displayTeam.html?id=746443227" style="color:var(--gold)">FA Full-Time</a>, read 3 December 2026. A match marked "TBC" had no result on the page when it was read. Dates can change, so check with the club.</p></div></section>
'''
con='''
<section class="pagehead" style="padding-bottom:22px"><div class="wrap"><p class="eyebrow">Get in touch</p><h1>Contact &amp; location</h1><p>Players, sponsors, volunteers and supporters are all welcome.</p></div></section>
<section style="padding-top:12px"><div class="wrap cgrid"><div><div class="card info"><h3>Home ground</h3><p><b>Thurnby Rangers Sports Ground</b><br>17 Dakyn Road<br>Leicester LE5 2ED</p>
<p><a class="btn ghost" href="https://www.google.com/maps/search/?api=1&amp;query=Thurnby+Rangers+Sports+Ground+17+Dakyn+Rd+Leicester+LE5+2ED">Open in Maps</a></p>
<h3 style="margin-top:20px">Club contact</h3><p>Email: <a href="mailto:thurnbyrangers@gmail.com">thurnbyrangers@gmail.com</a><br><small style="color:var(--mute)">Address listed on a public local directory.</small></p>
<p><a href="https://www.facebook.com/p/thurnby-rangers-football-club-61575237345259">Thurnby Rangers on Facebook</a></p>
<h3 style="margin-top:20px">Match days</h3><p>Home games are usually Saturdays at 14:00 or 15:00 in the Premier Division. See the <a href="fixtures.html">fixtures</a> for the exact times.</p></div>
<div class="card" style="margin-top:16px"><h3>Send a message</h3>
<form id="cf"><label for="n">Your name</label><input id="n" required autocomplete="name"><label for="e">Email</label><input id="e" type="email" required autocomplete="email"><label for="w">I am a</label><select id="w"><option>Player looking for a club</option><option>Sponsor</option><option>Volunteer</option><option>Supporter</option></select><label for="m">Message</label><textarea id="m" required></textarea><button class="btn" type="submit">Send message</button></form>
<div class="ok" id="cok" hidden>Demo form only. Nothing was sent. On the real site this would email the club.</div></div></div>
<div><iframe class="map" title="Map of Thurnby Rangers Sports Ground" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox=-1.0678%2C52.6301%2C-1.0478%2C52.6421&amp;layer=mapnik&amp;marker=52.636169%2C-1.0578257"></iframe>
<p class="note">Map data &copy; OpenStreetMap contributors. Marker is the pitch as geocoded from the club address.</p>
<div class="card" style="margin-top:16px"><h3>Away days</h3><p style="color:#d6dbd4;margin-top:8px">The next away trip and the ground address are always on the <a href="fixtures.html" style="color:var(--gold)">fixtures page</a>.</p></div></div></div></section>
'''
open('index.html','w').write(page('index.html','Thurnby Rangers FC | Leicester (concept demo)','Concept website for Thurnby Rangers FC, Leicester. Fixtures, results, squad and match day info.',home))
open('fixtures.html','w').write(page('fixtures.html','Fixtures & Results | Thurnby Rangers FC (concept demo)','Thurnby Rangers FC fixtures and results, 2026/27 Leicestershire Senior League Premier Division.',fix))
open('contact.html','w').write(page('contact.html','Contact & Location | Thurnby Rangers FC (concept demo)','How to find Thurnby Rangers Sports Ground, Dakyn Road, Leicester, and how to contact the club.',con))
