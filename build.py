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
<header class="top"><div class="wrap"><a class="brand" href="index.html"><img src="assets/badge-128.webp" alt="Thurnby Rangers FC badge" width="42" height="42"><span>Thurnby Rangers<small>FOOTBALL CLUB &middot; LEICESTER</small></span></a><nav class="nav" aria-label="Main">{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><h3>Thurnby Rangers FC</h3><p>Volunteer-led community football club in Leicester. Men's first team in the Everards Brewery Leicestershire Senior League Premier Division (Step 7).</p></div>
<div><h3>Pages</h3><ul><li><a href="index.html">Home</a></li><li><a href="fixtures.html">Fixtures &amp; Results</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h3>Find us</h3><ul><li>Thurnby Rangers Sports Ground</li><li>17 Dakyn Road, Leicester LE5 2ED</li><li><a href="https://www.facebook.com/p/thurnby-rangers-football-club-61575237345259">Club Facebook page</a></li></ul></div>
<p class="fine">Unofficial concept website made as a portfolio sample. It is not run by, or endorsed by, Thurnby Rangers FC. The club name and badge belong to the club. Fixtures and results are copied from the club's page on FA Full-Time (read {{ASOF}}) and may be out of date. Items marked "Sample" are placeholders, not facts.</p></div></footer>
<nav class="tabbar" aria-label="Main">{tab}</nav>
<script src="data.js"></script><script src="app.js"></script></body></html>'''.replace("{ASOF}","3 December 2026")

MUSEUM='''<section id="museum" class="museum"><div class="wrap"><p class="eyebrow">The club museum</p><h2>A walk through the scrapbook</h2>
<p class="mlead">Scroll down the board. Every clipping is built from a named source and the last room is about the people.</p>
<p class="label">Recreated clippings: our wording from the sources named, not scans of newspaper pages.</p>
<div class="board"><article class="clip" style="--rot:-2.2deg"><i class="pin"></i><p class="stamp">1988-89 to 1991-92</p><h3>Four in a row</h3><p>Charnwood Sunday League Premier Division champions four seasons running. Runners-up in 1992-93.</p><p class="src">Source: <a href="https://web.archive.org/web/20080706173457/http:/www.leicsfootball.co.uk/team-18.html">Archived club page (2008)</a> &middot; <a href="https://en.wikipedia.org/wiki/Thurnby_Rangers_F_C">Wikipedia</a></p></article>
<article class="clip" style="--rot:1.6deg"><i class="pin"></i><p class="stamp">1990s</p><h3>Saturday football</h3><p>The club moved to Saturday football. Leicester &amp; District League Division One champions 1995-96, with the Leicestershire &amp; Rutland Saturday Shield. League champions 1996-97, with the Saturday Junior Cup.</p><p class="src">Source: <a href="https://web.archive.org/web/20080706173457/http:/www.leicsfootball.co.uk/team-18.html">Archived club page (2008)</a></p></article>
<article class="clip" style="--rot:-1.4deg"><i class="pin"></i><p class="stamp">1997-98 and 2000-01</p><h3>Up to the Senior League</h3><p>Leicestershire Senior League Division One champions twice. The second title, in 2000-01, took the club up to the Premier Division.</p><p class="src">Source: <a href="https://fchd.info/THURNBYR.HTM">FCHD</a> &middot; <a href="https://web.archive.org/web/20080706173457/http:/www.leicsfootball.co.uk/team-18.html">Archived club page (2008)</a></p></article>
<article class="clip" style="--rot:2.0deg"><i class="pin"></i><p class="stamp">2001-02</p><h3>Cup double</h3><p>Leicestershire Senior League Cup and the Leicestershire &amp; Rutland Senior Cup in the same season. The Senior Cup came back again in 2005-06.</p><p class="src">Source: <a href="https://web.archive.org/web/20080706173457/http:/www.leicsfootball.co.uk/team-18.html">Archived club page (2008)</a> &middot; <a href="https://en.wikipedia.org/wiki/Thurnby_Rangers_F_C">Wikipedia</a></p></article>
<article class="clip" style="--rot:-1.8deg"><i class="pin"></i><p class="stamp">2004-05</p><h3>Champions</h3><p>Leicestershire Senior League Premier Division champions.</p><p class="src">Source: <a href="https://fchd.info/THURNBYR.HTM">FCHD</a> &middot; <a href="https://en.wikipedia.org/wiki/Thurnby_Rangers_F_C">Wikipedia</a></p></article>
<article class="clip" style="--rot:1.3deg"><i class="pin"></i><p class="stamp">2006-07 season</p><h3>The Vase</h3><p>An FA Vase first qualifying round tie at home to Clipstone Welfare. Lost 2-3. The date of the tie is not on record, so only the season is given.</p><p class="src">Source: <a href="https://fchd.info/THURNBYR.HTM">FCHD</a></p></article>
<article class="clip" style="--rot:-2.0deg"><i class="pin"></i><p class="stamp">2008-09</p><h3>Rangers and Nirvana</h3><p>The club merged with the youth club Leicester Nirvana to form Thurnby Nirvana, keeping the Premier Division place. The merged club was renamed Leicester Nirvana in 2015 and moved to Hamilton Park in 2016.</p><p class="src">Source: <a href="https://en.wikipedia.org/wiki/Thurnby_Rangers_F_C">Wikipedia</a> &middot; <a href="https://fchd.info/THURNBYR.HTM">FCHD</a></p></article>
<article class="clip" style="--rot:1.7deg"><i class="pin"></i><p class="stamp">2016 to 2018</p><h3>The name comes back</h3><p>By December 2016 Thurnby Rangers were a club in the Leicester District League again and signed a partnership with De Montfort University about the clubhouse. Students later drew up designs with history walls and trophy cabinets. In 2017-18 the club returned to the Leicestershire Senior League, finished Division One runners-up and went up.</p><p class="src">Source: <a href="https://www.dmu.ac.uk/about-dmu/news/2016/december/community-football-partnership-will-provide-a-wealth-of-student-opportunity.aspx">DMU 2016</a> &middot; <a href="https://fchd.info/THURNBYR.HTM">FCHD</a></p></article>

<article class="clip pat" style="--rot:-.8deg"><i class="pin g"></i><p class="stamp">The last room</p><h3>The man the pitch is named after</h3>
<div class="pat-grid"><div class="portrait" role="img" aria-label="Photo placeholder"><span>Photo to come from the club</span></div><div>
<p class="name">Pat Darby</p><p class="prole">Chairman and founder, on record 2016-2021</p></div></div>
<ul class="facts"><li><b>40+ years</b><span>involved with the club by 2016 (DMU)</span></li><li><b>Pat Darby Pitch</b><span>named by February 2020 (Lincs Online)</span></li><li><b>2021</b><span>Special Recognition Award, Leicestershire &amp; Rutland County FA</span></li></ul>
<p>Pat Darby was named in the press as the club's chairman and founder. By 2016 he had been involved for more than 40 years and was credited with securing the ground at Dakyn Road, building the clubhouse and guiding the club to almost every major Saturday and Sunday competition. In 2019 the vice chairman said he was at the ground every day getting things ready for the teams. The pitch at Dakyn Road is named after him, and in 2021 the county FA gave him a Special Recognition Award.</p>
<blockquote>&ldquo;His involvement for 42 years has secured their current home at Dakyn Road... and guided them to victory in almost all major Saturday and Sunday competitions.&rdquo;<cite>De Montfort University, December 2016</cite></blockquote>
<blockquote>&ldquo;The heartbeat of the community.&rdquo;<cite>The club's vice chairman on Pat Darby, Leicester Mercury, September 2019</cite></blockquote>
<p class="src">Sources: <a href="https://www.dmu.ac.uk/about-dmu/news/2016/december/community-football-partnership-will-provide-a-wealth-of-student-opportunity.aspx">DMU 2016</a> &middot; <a href="https://www.dmu.ac.uk/about-dmu/news/2018/february/football-club-impressed-with-dmu-redevelopment-designs-with-a-community-focus.aspx">DMU 2018</a> &middot; <a href="https://www.leicestermercury.co.uk/news/leicester-news/football-club-heart-leicester-community-3343290">Leicester Mercury 2019</a> &middot; <a href="https://www.lincsonline.co.uk/stamford/sport/attacking-artillery-helps-to-keep-cottesmore-firing-9099266/">Lincs Online 2020</a> &middot; <a href="https://www.leicestershirefa.com/news/2021/nov/10/long-service-awards">Leicestershire &amp; Rutland County FA 2021</a></p>
<p class="src">Written from public sources, not by the club. The club has not approved this text.</p></article>
</div>
<div class="notes"><h3>Where the sources disagree</h3><ul>
<li><b>Division One title.</b> Wikipedia gives 1995-96. FCHD gives 1997-98 and 2000-01, and the archived 2008 club page agrees with FCHD, so we use those. The 1995-96 title was in the Leicester &amp; District League.</li>
<li><b>Merger year.</b> Wikipedia says 2008, FCHD says 2009. Shown as 2008-09.</li>
<li><b>Chairman's name.</b> DMU's 2016 article spells it "Derby". Every other source spells it Darby.</li>
<li><b>Founding year.</b> No source gives one. The board opens at 1988, the first honours on record. The club is older than that.</li></ul></div></div></section>'''
home='''
<section class="hero" style="padding:0"><div class="wrap"><div><p class="eyebrow">Everards Brewery Leicestershire Senior League &middot; Premier Division</p>
<h1>Thurnby<em>Rangers</em></h1><p class="lead" style="margin:12px 0 16px">Red and green, Dakyn Road. Come down and back the lads.</p>
<div class="btns"><a class="btn" href="fixtures.html">Fixtures &amp; results</a><a class="btn ghost" href="#museum">Take the tour</a></div>
</div>
<img class="crest" src="assets/badge-320.webp" srcset="assets/badge-320.webp 320w, assets/badge-640.webp 640w" sizes="(min-width:760px) 300px, 88px" alt="Thurnby Rangers FC badge" width="300" height="300"></div></section>
<div class="ticker" aria-hidden="true"><div><span>Match day at Dakyn Road</span><span>Red &amp; green army</span><span>Support your local club</span><span>Step 7 football</span><span>Match day at Dakyn Road</span><span>Red &amp; green army</span><span>Support your local club</span><span>Step 7 football</span></div></div>
<section style="padding-top:20px"><div class="wrap"><div class="grid2"><article class="card next" id="next"><noscript>Enable JavaScript to see the next fixture, or open the <a href="fixtures.html">fixtures page</a>.</noscript></article><article class="card last" id="last"></article></div>
<p class="note">Fixtures and results copied from FA Full-Time, read 3 December 2026. Always check with the club before travelling.</p><a class="tour" href="#museum"><span>New</span><b>Walk through the club museum</b><small>Honours, mergers and the chairman, from the scrapbook</small></a></div></section>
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
'''+MUSEUM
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
<div class="card" style="margin-top:16px;border-color:var(--gold)"><h3>About this site</h3><p style="color:#d6dbd4;margin-top:8px">This is an unofficial concept website built as a portfolio piece. If the club wants it, it is theirs to take.</p></div>
<div class="card" style="margin-top:16px"><h3>Away days</h3><p style="color:#d6dbd4;margin-top:8px">The next away trip and the ground address are always on the <a href="fixtures.html" style="color:var(--gold)">fixtures page</a>.</p></div></div></div></section>
'''
open('index.html','w').write(page('index.html','Thurnby Rangers FC | Leicester (concept demo)','Concept website for Thurnby Rangers FC, Leicester. Fixtures, results, squad and match day info.',home))
open('fixtures.html','w').write(page('fixtures.html','Fixtures & Results | Thurnby Rangers FC (concept demo)','Thurnby Rangers FC fixtures and results, 2026/27 Leicestershire Senior League Premier Division.',fix))
open('contact.html','w').write(page('contact.html','Contact & Location | Thurnby Rangers FC (concept demo)','How to find Thurnby Rangers Sports Ground, Dakyn Road, Leicester, and how to contact the club.',con))
