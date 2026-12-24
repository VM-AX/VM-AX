"""Build a self-contained GitHub profile from public data, using the Python standard library."""
import collections
import datetime as dt
import json
import math
import os
from pathlib import Path
import re
import time
from html import escape
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "profile"
USER = "VM-AX"
INK, SUB, MINT, PURPLE = "#f2f3ff", "#b6b7cd", "#62f5d9", "#b49aff"
COLORS = {"JavaScript":"#ffdf5b","CSS":"#ae8aff","Java":"#ff9275","C++":"#68a2ff","HTML":"#ff6584","Python":"#61c7eb","TypeScript":"#70aaff"}
FONT = "Segoe UI,DejaVu Sans,Arial,sans-serif"
MONO = "Consolas,DejaVu Sans Mono,monospace"

def api(path, **params):
    headers = {"User-Agent":"VM-AX-readme","Accept":"application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    request = Request("https://api.github.com/" + path + "?" + urlencode(params),headers=headers)
    for attempt in range(3):
        try:
            with urlopen(request, timeout=25) as r:
                return json.load(r), r.headers.get("Link","")
        except HTTPError as e:
            if e.code < 500 and e.code != 429: raise
            if attempt == 2: raise
        except (URLError,TimeoutError):
            if attempt == 2: raise
        time.sleep(3 * (attempt+1))

def measure():
    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(days=364)).strftime("%Y-%m-%dT00:00:00Z")
    public = []
    page = 1
    while True:
        repos, links = api("users/"+USER+"/repos",type="owner",page=page,per_page=100)
        public.extend(r for r in repos if not r["private"] and not r["fork"] and r["owner"]["login"].lower()==USER.lower())
        if 'rel="next"' not in links: break
        page += 1
    counts = collections.Counter()
    daily = collections.Counter()
    for repo in public:
        path = "repos/" + USER + "/" + quote(repo["name"],safe="") + "/"
        if repo["name"].lower()!=USER.lower():
            counts.update(api(path+"languages")[0])
        try:
            commit_page = 1
            while True:
                result, links = api(path+"commits", author=USER, since=since, per_page=100, page=commit_page)
                for item in result:
                    stamp = dt.date.fromisoformat(item["commit"]["committer"]["date"][:10])
                    if 0 <= (now.date()-stamp).days < 365:
                        daily[stamp] += 1
                if 'rel="next"' not in links: break
                commit_page += 1
        except HTTPError as e:
            if e.code!=409 or repo["size"]: raise
    prs,_=api("search/issues",q="is:pr is:public author:"+USER,per_page=1)
    if prs["incomplete_results"]: raise RuntimeError("Incomplete pull request count")
    if not public or not counts: raise RuntimeError("No public project data")
    return counts, [len(public),sum(daily.values()),prs["total_count"],sum(r["stargazers_count"] for r in public)],now.date(), daily

def txt(x,y,label,size=22,fill=INK,anchor="start",weight=500,font=FONT):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(str(label))}</text>'

def rect(x,y,w,h,fill,rx=0,stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'

def svg(w,h,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title>'

def dashboard(counts, values, today, daily):
    date=today.strftime("%d %b %Y").upper()
    total = sum(counts.values())
    pairs = sorted(counts.items(),key=lambda pair:(-pair[1],pair[0]))
    if len(pairs)>7: pairs = pairs[:6]+[("Other",sum(v for _,v in pairs[6:]))]
    rows = [(k,v/total) for k,v in pairs]
    n = len(rows)
    h = max(434,157+54*n)
    out = [svg(1100,h+389,"Language usage and public GitHub activity for "+USER),
    """<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#17132b"/><stop offset="1" stop-color="#070910"/></linearGradient>
    <linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#56ffde" stop-opacity=".65"/><stop offset="1" stop-color="#8364ff" stop-opacity=".25"/></linearGradient>
    <style>@media(prefers-reduced-motion:no-preference){.bar{animation:grow 1.25s ease both;transform-box:fill-box;transform-origin:left center}@keyframes grow{from{transform:scaleX(.01)}to{transform:scaleX(1)}}.pulse{animation:pulse 3s infinite}@keyframes pulse{50%{opacity:.3}}}</style></defs>"""]
    for x,w in [(1,529),(544,555)]: out.append(rect(x,1,w,h-1,"url(#a)",18,"#54476e"))
    out += [txt(30,49,"Language radar",27,MINT,weight=700),txt(574,49,"Code by language",27,MINT,weight=700)]
    cx,cy,r=265,(h+14)/2, min(130,(h-190)/2)
    def coord(i,scale):
        a=2*math.pi*i/max(n,3)
        return (cx+scale*r*math.sin(a),cy-scale*r*math.cos(a))
    def points(factors):
        return " ".join("%.1f,%.1f"%coord(i,v) for i,v in enumerate(factors))
    if n>=3:
        for i in range(1,6):
            out.append(f'<polygon points="{points([i/5]*n)}" stroke="#403959" stroke-width="1.5" fill="none"/>')
        for i in range(n):
            x,y=coord(i,1)
            out.append(f'<path d="M{cx} {cy} L{x} {y}" stroke="#463e62"/>')
        # Logarithmic axes keep small but real languages visible at mobile sizes.
        radii=[math.log1p(v*1000)/math.log1p(1000) for k,v in rows]
        out.append(f'<polygon points="{points(radii)}" fill="url(#b)" stroke="{MINT}" stroke-width="3"/>')
        for i,(key,v) in enumerate(rows):
            x,y=coord(i,radii[i])
            out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#bdfff1"/>')
            x,y=coord(i,1.24)
            fs=min(20,185/max(1,len(key)))
            x=max(15+len(key)*fs*.33,min(515-len(key)*fs*.33,x))
            out.append(txt(x,y+7,key,fs,INK,"middle",600))
        out.append(txt(265,h-22,"Log scale · share of code",18,SUB,"middle"))
    else:
        out += [txt(cx,cy,rows[0][0],34,INK,"middle"),txt(cx,cy+42,"Most used language",21,SUB,"middle")]
    x=574
    for i,(k,v) in enumerate(rows):
        color=COLORS.get(k,[MINT,PURPLE,"#eda7ff","#4dadff","#f08f71","#cdd370","#94a2b7"][i])
        out.append(rect(x,77,496*v,11,color))
        x+=496*v
        y=133+i*(h-150)/n
        pct=f"{v:.2%}" if v>=.0001 else "<0.01%"
        out += [f'<circle cx="581" cy="{y-7}" r="6" fill="{color}"/>',txt(600,y,k,22,INK,weight=600),txt(1069,y,pct,22,MINT,"end",600,MONO),rect(575,y+14,495,7,"#2a2641",3),f'<g class="bar">'+rect(575,y+14,max(3,495*v),7,color,3)+'</g>']
    out += [txt(574,h-20,"LAST SYNC",17,SUB,font=MONO),txt(1068,h-20,date,18,SUB,"end",font=MONO),rect(1,h+14,1098,124,"url(#a)",18,"#54476e")]
    for i,(label,val) in enumerate(zip(["Repositories","Commits · 365d","Pull requests","Stars earned"],values)):
        x=138+i*275
        if i:out.append(rect(x-138,h+38,1,76,"#3c3655"))
        out += [txt(x,h+57,label,21,SUB,"middle",600),txt(x,h+111,f"{val:,}",43,MINT,"middle",700,MONO)]
    # Each column is a calendar week. Skip days outside the rolling year.
    first = today - dt.timedelta(days=364)
    monday = first - dt.timedelta(days=first.weekday())
    out += [rect(1,h+153,1098,235,"#0b1019",18,"#2c4450"),
            txt(31,h+195,"Commit activity",26,MINT,weight=700),
            txt(1067,h+193,f"{len(daily)} active days  /  365",19,SUB,"end",font=MONO)]
    colors = ["#1b2834","#155552","#16897e","#2ad3b4","#91ffe5"]
    for i in range(365):
        day=first+dt.timedelta(days=i)
        col=(day-monday).days//7
        x=74+col*18.8
        if day.day==1 and col<51: out.append(txt(x,h+226,day.strftime("%b"),15,SUB,font=MONO))
        n=daily.get(day,0)
        fill=colors[sum(n>=limit for limit in [1,3,6,10])]
        out.append(rect(round(x,2),h+237+day.weekday()*19,15.5,15.5,fill,3))
    for i,label in [(0,"Mon"),(2,"Wed"),(4,"Fri"),(6,"Sun")]:
        out.append(txt(28,h+250+i*19,label,15,SUB,font=MONO))
    return "\n".join(out+["</svg>"])

def skills(counts):
    icons=json.loads((ROOT/"scripts/icons.json").read_text(encoding="utf8"))
    names=list(icons)+[k for k in sorted(counts) if k not in icons]
    groups=[
        ("Languages",["JavaScript","Java","C++","HTML","CSS"]+[k for k in names if k not in icons]),
        ("Frontend",["React","Tailwind CSS","Vite"]),
        ("Backend & data",["Node.js","Express","MongoDB","Mongoose"]),
        ("Tools",["Git","GitHub","npm","JSON"]),
    ]
    width=942
    height=292+max(0, math.ceil(len(groups[0][1])/7)-1)*65
    out=[svg(width,height,", ".join(names)), """<style>@media(prefers-reduced-motion:no-preference){.edge{animation:glow 6s ease infinite}@keyframes glow{0%,36%,100%{opacity:.05}15%{opacity:.7}}}</style>"""]
    out.append(rect(1,1,width-2,height-2,"#0a1017",15,"#29394a"))
    for gi,(label,keys) in enumerate(groups):
        x0=75+(gi%2)*455
        y0=40+(height-151 if gi>1 else 0)
        out.append(txt(x0,y0,label,23,MINT,weight=650,font=MONO))
        for i,k in enumerate(keys):
            x=x0+i%7*61
            y=y0+15+i//7*65
            out += [f'<g transform="translate({x} {y}) scale(.81)"><title>{escape(k)}</title>',rect(0,0,65,65,"#171b29",13,"#34344b"),f'<rect class="edge" width="65" height="65" rx="13" fill="none" stroke="#8c79ff" stroke-width="2" opacity=".1" style="animation-delay:-{(gi*5+i)*.21:.2f}s"/>']
            if k in icons:out.append(icons[k])
            else:
                name=k if len(k)<=6 else k[:5]+"…"
                out.append(txt(32,40,name,min(26,86/len(name)),MINT,"middle",700,MONO))
            out.append("</g>")
    return "\n".join(out+["</svg>"])

if __name__=="__main__":
    from xml.etree.ElementTree import fromstring
    counts,values,today,daily=measure()
    print(counts,values,today)
    images={"activity.svg":dashboard(counts,values,today,daily),"skills.svg":skills(counts)}
    for content in images.values():fromstring(content)
    OUT.mkdir(exist_ok=True)
    for name,content in images.items():(OUT/name).write_text(content+"\n",encoding="utf8")
