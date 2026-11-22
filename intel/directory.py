"""Directory service: render the index as one static, searchable HTML page.

Third-party text is untrusted. It is embedded as JSON with '<' escaped, and the
page builds every element with textContent (never innerHTML), so a malicious
description cannot inject markup or script. A Content-Security-Policy blocks
all network access from the page.
"""

from __future__ import annotations

import json

FIELDS = ["id", "name", "repo", "author", "url", "license", "license_class", "license_note",
          "description", "category", "stage", "stars", "maintenance", "archived", "repo_pushed_at",
          "trust", "requires_approval", "indexed_at"]


def _public(rec: dict) -> dict:
    out = {k: rec.get(k) for k in FIELDS}
    out["url"] = rec["url"] if str(rec.get("url", "")).startswith("https://github.com/") else None
    out["quality"] = rec["quality"]["score"]
    out["spec_compliant"] = rec["spec"]["compliant"]
    out["spec_issues"] = rec["spec"]["issues"]
    out["risk"] = rec["security"]["risk"]
    out["findings"] = sorted({f["message"] for f in rec["security"]["findings"]})[:6]
    out["version"] = (rec["version"].get("declared") or "") + " @" + rec["version"]["blob_sha"][:7]
    out["history"] = rec.get("history", [])
    out["deps"] = rec["dependencies"]["python"] + rec["dependencies"]["node"]
    return out


def render(index: dict) -> str:
    data = [_public(r) for r in sorted(index["skills"].values(), key=lambda r: r["id"])]
    payload = json.dumps({"generated_at": index.get("generated_at"), "skills": data},
                         ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e")
    return TEMPLATE.replace("__DATA__", payload)


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src 'none'; base-uri 'none'; form-action 'none'">
<title>Skills Directory</title>
<style>
:root{--bg:#fafaf9;--surface:#fff;--text:#1c1917;--muted:#57534e;--line:#e7e5e4;--accent:#0f766e;
--ok:#15803d;--warn:#b45309;--bad:#b91c1c;--font:ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;
--mono:ui-monospace,"SF Mono",Menlo,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0c0a09;--surface:#1c1917;--text:#f5f5f4;
--muted:#a8a29e;--line:#292524;--accent:#2dd4bf;--ok:#4ade80;--warn:#fbbf24;--bad:#f87171}}
:root[data-theme="dark"]{--bg:#0c0a09;--surface:#1c1917;--text:#f5f5f4;--muted:#a8a29e;--line:#292524;
--accent:#2dd4bf;--ok:#4ade80;--warn:#fbbf24;--bad:#f87171}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 var(--font)}
header,main{max-width:1100px;margin:0 auto;padding:24px 16px}
h1{font-size:22px;margin:0 0 4px;letter-spacing:-.01em}h1 span{color:var(--accent)}
.sub{color:var(--muted);margin:0}
.controls{display:grid;grid-template-columns:2fr repeat(4,1fr);gap:8px;margin:16px 0}
@media (max-width:720px){.controls{grid-template-columns:1fr 1fr}.controls input{grid-column:1/-1}}
input,select{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:6px;background:var(--surface);color:var(--text);font:inherit}
.count{color:var(--muted);font-size:13px;margin-bottom:8px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:14px;display:flex;flex-direction:column;gap:8px;min-width:0}
.card h2{font-size:16px;margin:0;font-family:var(--mono);overflow-wrap:anywhere}
.src{font-size:13px;color:var(--muted);overflow-wrap:anywhere}.src a{color:var(--accent)}
.desc{margin:0;overflow-wrap:anywhere}.desc.hidden{color:var(--muted);font-style:italic}
.tags{display:flex;flex-wrap:wrap;gap:6px}.tag{font-size:12px;border:1px solid var(--line);border-radius:999px;padding:1px 8px;color:var(--muted)}
.risk-low{color:var(--ok);border-color:currentColor}.risk-medium{color:var(--warn);border-color:currentColor}
.risk-high,.risk-blocked{color:var(--bad);border-color:currentColor}
details{font-size:13px;color:var(--muted)}summary{cursor:pointer}
.bar{height:4px;background:var(--line);border-radius:2px}.bar i{display:block;height:100%;background:var(--accent);border-radius:2px}
footer{color:var(--muted);font-size:13px;max-width:1100px;margin:0 auto;padding:16px}
</style>
</head>
<body>
<header>
<h1>REALITY OS <span>Skills Directory</span></h1>
<p class="sub">Third-party Agent Skills found on GitHub. All are <b>untrusted</b> unless marked approved. Quality scores are heuristics, not reviews. Get every skill from its original source.</p>
<div class="controls">
<input id="q" type="search" placeholder="Search name, description, author…" aria-label="Search">
<select id="cat" aria-label="Category"><option value="">All categories</option></select>
<select id="lic" aria-label="License"><option value="">All licenses</option><option>permissive</option><option>copyleft</option><option>unknown</option></select>
<select id="risk" aria-label="Risk"><option value="">Any risk</option><option>low</option><option>medium</option><option>high</option><option>blocked</option></select>
<select id="sort" aria-label="Sort"><option value="quality">Sort: quality</option><option value="stars">Sort: stars</option><option value="name">Sort: name</option></select>
</div>
<div class="count" id="count"></div>
</header>
<main><div class="grid" id="grid"></div></main>
<footer id="foot"></footer>
<script id="data" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent);
const $=id=>document.getElementById(id);
const el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=String(text);return e};
[...new Set(D.skills.map(s=>s.category))].sort().forEach(c=>$('cat').append(new Option(c,c)));
$('foot').textContent='Index generated '+(D.generated_at||'unknown')+' · '+D.skills.length+' skills · Static page: no tracking, no network requests.';
function card(s){
 const c=el('article','card');c.append(el('h2',null,s.name));
 const src=el('div','src');
 if(s.url){const a=el('a',null,s.repo+(s.url.includes('/tree/')?'/'+s.id.split(':').slice(2).join(':'):''));a.href=s.url;a.rel='noopener noreferrer';a.target='_blank';src.append(a)}else src.append(s.repo);
 src.append(' · by '+s.author+' · '+(s.license||'no license')+' ('+s.license_class+')');c.append(src);
 c.append(s.description?el('p','desc',s.description):el('p','desc hidden','Description not shown: '+(s.license_note||'license unclear')+'. See the source.'));
 const t=el('div','tags');
 [s.category,s.stage+' stage','★ '+s.stars,s.maintenance,s.spec_compliant?'spec ✓':'spec issues',s.trust].forEach(x=>t.append(el('span','tag',x)));
 t.append(el('span','tag risk-'+s.risk,'risk: '+s.risk));c.append(t);
 const q=el('div');q.append(el('div','src','Quality '+s.quality+'/100 (heuristic)'));const b=el('div','bar');const i=el('i');i.style.width=s.quality+'%';b.append(i);q.append(b);c.append(q);
 const d=el('details');d.append(el('summary',null,'Details & version history'));
 const ul=el('ul');
 [['Version',s.version],['Last push',s.repo_pushed_at],['Indexed',s.indexed_at],['Dependencies',s.deps.join(', ')||'none detected'],
  ['Spec issues',s.spec_issues.join('; ')||'none'],['Security findings',s.findings.join('; ')||'none'],['License note',s.license_note||'—']]
  .forEach(([k,v])=>ul.append(el('li',null,k+': '+(v??'unknown'))));
 s.history.forEach(h=>ul.append(el('li',null,'Seen '+h.blob_sha.slice(0,7)+' at '+h.seen_at)));
 d.append(ul);c.append(d);return c}
function draw(){
 const q=$('q').value.toLowerCase().trim(),cat=$('cat').value,lic=$('lic').value,risk=$('risk').value,sort=$('sort').value;
 let r=D.skills.filter(s=>(!cat||s.category===cat)&&(!lic||s.license_class===lic)&&(!risk||s.risk===risk)&&
  (!q||[s.name,s.description,s.author,s.repo,s.category].join(' ').toLowerCase().includes(q)));
 r.sort((a,b)=>sort==='name'?a.name.localeCompare(b.name):sort==='stars'?b.stars-a.stars:b.quality-a.quality);
 $('grid').replaceChildren(...r.map(card));$('count').textContent=r.length+' of '+D.skills.length+' skills'}
['q','cat','lic','risk','sort'].forEach(id=>$(id).addEventListener('input',draw));draw();
</script>
</body>
</html>
"""
