#!/usr/bin/env python3
"""Build review.html from CH*.md chapter files."""

import os
import re
import json

# Configuration
NOTES_DIR = os.path.dirname(os.path.abspath(__file__)) + "/复习笔记"
OUTPUT_FILE = os.path.dirname(os.path.abspath(__file__)) + "/复习笔记/review.html"

# Chapter metadata (id, title, emoji, color, desc)
CHAPTERS = [
    ("CH0", "课程介绍", "📚", "#4a6fa5", "课程信息·教材·教学安排"),
    ("CH1", "绪论与算法分析", "🧮", "#2e7d32", "基本概念·ADT·时间复杂度·8道作业"),
    ("CH2", "线性表", "📏", "#1565c0", "顺序表·链表·插入删除·有序合并"),
    ("CH3", "栈和队列", "🗂️", "#e65100", "顺序栈·链栈·循环队列·代码实现"),
    ("CH4", "串", "🔤", "#c62828", "KMP·next数组·模式匹配"),
    ("CH5", "数组和广义表", "🧊", "#6a1b9a", "矩阵压缩·稀疏矩阵·三元组转置"),
    ("CH6", "树和二叉树", "🌳", "#00838f", "遍历·线索化·Huffman·BST"),
    ("CH7", "图", "🔗", "#f57f17", "DFS·BFS·最小生成树·最短路径"),
    ("CH8", "查找", "🔍", "#bf360c", "折半·BST·AVL·哈希·ASL"),
    ("CH9", "排序", "🔄", "#283593", "八大排序·手算模拟·稳定性对比"),
    ("CH10", "递归与分治", "🔄", "#1a7a9a", "递归·二分搜索·合并排序·棋盘覆盖"),
    ("CH11", "贪心算法", "🎯", "#ad1457", "活动安排·背包问题·最优装载"),
    ("CH12", "回溯算法", "🔙", "#4e342e", "n皇后·图着色·旅行商"),
]

def read_chapter(ch_id):
    """Read a chapter markdown file, split into knowledge and homework."""
    filepath = os.path.join(NOTES_DIR, f"{ch_id}.md")
    if not os.path.exists(filepath):
        print(f"  WARNING: {filepath} not found")
        return "", ""

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # Split at homework marker: ## ✏️  【作业】 or ## ✏️ 【作业】
    # Also handle existing patterns like ## ✏️ 【作业实战】
    hw_marker = "## ✏️"
    hw_pos = text.find(hw_marker)

    if hw_pos == -1:
        return text, ""

    knowledge = text[:hw_pos].strip()
    homework_text = text[hw_pos:].strip()

    return knowledge, homework_text

def escape_for_script(text):
    """Escape text for embedding in a <script> tag."""
    if not text:
        return ""
    # Replace </script> with the escaped version
    text = text.replace("</script>", "<\\/script>")
    return text

def build_html():
    """Generate the complete HTML file."""
    print("Reading chapter files...")

    # Read all chapters
    md_contents = {}
    hw_contents = {}
    chapters_data = []

    for ch_id, title, emoji, color, desc in CHAPTERS:
        md, hw = read_chapter(ch_id)
        md_contents[ch_id] = md
        hw_contents[ch_id] = hw
        has_hw = 1 if hw else 0
        chapters_data.append({
            "id": ch_id,
            "title": title,
            "emoji": emoji,
            "color": color,
            "desc": desc,
            "has_hw": has_hw
        })

        md_len = len(md)
        hw_len = len(hw)
        print(f"  {ch_id}: md={md_len}chars, hw={hw_len}chars")

    cs_json = json.dumps(chapters_data, ensure_ascii=False)

    print(f"\nGenerating HTML...")

    # Build the HTML
    html = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>DS复习站 · 数据结构与算法</title>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#f0f2f5;--card-bg:#fff;--text:#1a1a2e;--sec:#555;--bor:#e0e0e0;--shad:rgba(0,0,0,.08);--pre-bg:#1a1a2e;--pre-c:#e0e0e0;--blk-bg:#f0fdfa;--hl-bg:#fff3cd;--tb-bg:#e8e8e8}
[data-theme=dark]{--bg:#0f172a;--card-bg:#1e293b;--text:#e2e8f0;--sec:#94a3b8;--bor:#334155;--shad:rgba(0,0,0,.3);--pre-bg:#0f172a;--pre-c:#e2e8f0;--blk-bg:#0c1f1e;--hl-bg:#3d2e00;--tb-bg:#1e293b}
body{font-family:-apple-system,"Segoe UI","Noto Sans SC",sans-serif;background:var(--bg);color:var(--text);transition:background .3s,color .3s}
.topbar{position:sticky;top:0;z-index:100;background:linear-gradient(135deg,#0d9488,#0891b2);color:#fff;padding:0 24px;height:56px;display:flex;align-items:center;justify-content:space-between}
.topbar-left{display:flex;align-items:center;gap:14px}.topbar h1{font-size:18px;font-weight:700;cursor:pointer}
.topbar-right{display:flex;align-items:center;gap:8px}
.topbar-right input{padding:6px 14px;border:none;border-radius:20px;font-size:13px;width:160px;outline:none;background:rgba(255,255,255,.2);color:#fff}
.topbar-right input::placeholder{color:rgba(255,255,255,.6)}.topbar-right input:focus{background:#fff;color:#333;width:200px}
.tb-btn{padding:5px 12px;border:1px solid rgba(255,255,255,.35);border-radius:16px;background:rgba(255,255,255,.12);color:#fff;cursor:pointer;font-size:13px}
.tb-btn:hover{background:rgba(255,255,255,.3)}
.page{display:none;max-width:960px;margin:0 auto;padding:24px}.page.active{display:block}
.hero{border-radius:16px;padding:32px 36px;color:#fff;margin-bottom:24px;position:relative;overflow:hidden;background:linear-gradient(135deg,#0d9488,#0891b2)}
.hero::before{content:"";position:absolute;top:-60px;right:-60px;width:200px;height:200px;border-radius:50%;background:rgba(255,255,255,.08)}
.hero::after{content:"";position:absolute;bottom:-40px;left:-40px;width:150px;height:150px;border-radius:50%;background:rgba(255,255,255,.05)}
.hero h2{font-size:24px;position:relative;z-index:1}.hero p{font-size:14px;opacity:.9;position:relative;z-index:1}
.stats{display:flex;gap:24px;margin-top:14px;position:relative;z-index:1}
.stat{text-align:center;background:rgba(255,255,255,.12);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-radius:12px;padding:8px 18px;min-width:70px}
.stat-n{font-size:22px;font-weight:700}.stat-l{font-size:11px;opacity:.8}
.section{margin-bottom:20px}.section h3{font-size:15px;color:var(--sec);margin-bottom:10px;padding-left:10px;border-left:3px solid #0d9488;padding:6px 10px;border-radius:0 6px 6px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.card{border-radius:12px;text-align:center;cursor:pointer;font-size:14px;font-weight:500;position:relative;overflow:hidden;background:var(--card-bg);border:1px solid var(--bor);transition:.3s;box-shadow:0 1px 3px var(--shad)}
.card:hover{transform:translateY(-4px);box-shadow:0 8px 25px var(--shad)}
.card-top{height:4px;width:100%}.card-body{padding:16px 12px;display:flex;flex-direction:column;align-items:center;min-height:80px}
.card .ic{font-size:32px;display:block;margin-bottom:4px}
.card .bdg{position:absolute;top:6px;right:6px;font-size:10px;padding:2px 10px;border-radius:10px;color:#fff;background:#e63946;z-index:2}
.chapter-header{padding:24px 28px;border-radius:14px;color:#fff;margin-bottom:16px;position:relative;overflow:hidden}
.chapter-header::before{content:"";position:absolute;top:-30px;right:-30px;width:120px;height:120px;border-radius:50%;background:rgba(255,255,255,.1)}
.chapter-header .ic{font-size:40px;display:block;position:relative;z-index:1}
.chapter-header h2{font-size:22px;position:relative;z-index:1}
.chapter-header .desc{font-size:13px;opacity:.9;position:relative;z-index:1}
.breadcrumb{font-size:13px;margin-bottom:14px;color:var(--sec)}
.breadcrumb span{cursor:pointer;color:#0d9488}.breadcrumb .sep{color:var(--bor)}
.tabs{display:flex;margin-bottom:16px;background:var(--tb-bg);border-radius:10px;padding:4px;max-width:320px}
.tab{padding:8px 20px;border-radius:8px;cursor:pointer;font-size:14px;font-weight:500;text-align:center;flex:1;transition:.2s;color:var(--sec)}
.tab.active{background:var(--card-bg);color:#0d9488;box-shadow:0 1px 4px var(--shad)}
.tab:hover:not(.active){color:#0d9488}
.content{background:var(--card-bg);border-radius:14px;padding:28px 32px;line-height:1.8;font-size:15px;overflow-x:auto;box-shadow:0 1px 4px var(--shad)}
.content h1{font-size:24px;margin-bottom:14px;padding-bottom:8px;border-bottom:3px solid #0d9488;color:var(--text)}
.content h2{font-size:19px;margin:22px 0 10px;color:#0d9488}
.content h3{font-size:16px;margin:18px 0 8px}
.content p{margin:8px 0}.content ul,.content ol{margin:6px 0;padding-left:22px}.content li{margin:3px 0}
.content blockquote{border-left:4px solid #0d9488;margin:14px 0;padding:10px 18px;background:var(--blk-bg);border-radius:0 8px 8px 0}
.content code{background:var(--tb-bg);padding:2px 5px;border-radius:4px;font-size:14px;color:var(--text)}
.content pre{background:var(--pre-bg);color:var(--pre-c);padding:14px 18px;border-radius:8px;overflow-x:auto;margin:14px 0;font-size:14px}
.content pre code{background:none;padding:0;color:var(--pre-c)}
.content table{border-collapse:separate;border-spacing:0;width:100%;margin:14px 0;font-size:14px;border-radius:8px;overflow:hidden}
.content th,.content td{border:1px solid var(--bor);padding:8px 12px;text-align:left}
.content th{background:linear-gradient(135deg,#0d9488,#0891b2);color:#fff}
.content tr:nth-child(even){background:var(--blk-bg)}
.content hr{border:none;border-top:2px solid var(--bor);margin:24px 0}
.tag-r{background:#fce4ec;color:#c62828;font-size:11px;padding:2px 10px;border-radius:12px}
.tag-b{background:#e3f2fd;color:#1565c0;font-size:11px;padding:2px 10px;border-radius:12px}
.q-ans{background:#f0fdf4;border:1px solid #86efac;border-radius:10px;padding:14px 18px;margin:8px 0;font-size:14px;display:none}
.q-btn{padding:6px 18px;border-radius:16px;cursor:pointer;font-size:13px;font-weight:500;background:#0d9488;color:#fff;border:none;margin:4px 0;transition:.2s}
.q-btn:hover{background:#0f766e}
.nav-bar{display:flex;justify-content:space-between;margin-top:20px;gap:8px}
.nav-btn{padding:8px 20px;border-radius:20px;cursor:pointer;font-size:13px;font-weight:500;background:var(--card-bg);color:#0d9488;border:1px solid #0d9488;transition:.2s}
.nav-btn:hover{background:#0d9488;color:#fff}
.nav-btn.dis{opacity:.3;cursor:default;pointer-events:none}
.toc{position:fixed;right:12px;top:76px;width:170px;max-height:60vh;overflow-y:auto;padding:10px;background:var(--card-bg);border-radius:10px;border:1px solid var(--bor);z-index:50;font-size:12px}
.toc h4{font-size:11px;color:var(--sec);margin-bottom:4px}
.toc a{display:block;padding:2px 6px;color:var(--sec);text-decoration:none;border-radius:3px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:12px}
.toc a:hover{background:var(--blk-bg);color:#0d9488}
.back-top{position:fixed;bottom:30px;right:30px;width:40px;height:40px;border-radius:50%;background:#0d9488;color:#fff;border:none;cursor:pointer;font-size:18px;z-index:99;opacity:0;visibility:hidden;transition:.3s;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 12px rgba(13,148,136,.4)}
.back-top.show{opacity:1;visibility:visible}.back-top:hover{background:#0f766e;transform:translateY(-2px)}
.sp{display:none;position:fixed;top:56px;left:0;right:0;bottom:0;background:var(--bg);z-index:90;padding:16px;overflow-y:auto}
.sp.open{display:block}.sr{max-width:960px;margin:0 auto}
.si{padding:12px 16px;background:var(--card-bg);border-radius:8px;margin-bottom:8px;cursor:pointer;border:1px solid var(--bor)}
.si:hover{border-color:#0d9488}
.si .st{font-weight:600;color:#0d9488;margin-bottom:2px}
.si .ss{font-size:13px;color:var(--sec)}
@media(max-width:600px){.topbar-right input{width:100px}.topbar-right input:focus{width:140px}.content{padding:16px}.hero{padding:24px 18px}.toc{display:none}}
</style>
</head>
<body>
<div class="topbar"><div class="topbar-left"><h1 onclick="goHome()">📚 DS</h1></div><div class="topbar-right"><input type="text" placeholder="Search..." onfocus="openSearch()" readonly><button class="tb-btn" onclick="toggleTheme()" id="themeBtn">🌙</button></div></div>
<div class="page active" id="home"><div class="hero"><h2>📚 数据结构与算法分析 — 复习站</h2><p>HUST · 人工智能与自动化学院 · 13章全覆盖 · 含作业与解析</p><div class="stats"><div class="stat"><div class="stat-n">13</div><div class="stat-l">Chapters</div></div><div class="stat"><div class="stat-n" id="hwCount">0</div><div class="stat-l">Homework</div></div></div></div><div class="section" id="s1"><h3>Core</h3><div class="grid" id="g1"></div></div><div class="section" id="s2"><h3>Advanced</h3><div class="grid" id="g2"></div></div></div>
<div class="page" id="cp"></div>
<div class="toc" id="toc"></div>
<button class="back-top" id="backTop" onclick="scrollTop()">↑</button>
<div class="sp" id="sp"></div>
"""

    # Write chapter script tags
    for ch_id, _, _, _, _ in CHAPTERS:
        md_val = escape_for_script(md_contents.get(ch_id, ""))
        hw_val = escape_for_script(hw_contents.get(ch_id, ""))

        html += f'<script type="text/markdown" id="md-{ch_id}">\n{md_val}\n</script>\n'
        if hw_val:
            html += f'<script type="text/hw" id="hw-{ch_id}">\n{hw_val}\n</script>\n'

    # Write JS section (use .replace for JSON to avoid f-string brace issues)
    js_code = r"""<script>
var cs=""" + cs_json + r""";

function goHome(){document.querySelectorAll(".page").forEach(function(p){p.classList.remove("active")});document.getElementById("home").classList.add("active")}
function renderHome(){var a=cs.slice(0,10),b=cs.slice(10);
document.getElementById("g1").innerHTML=a.map(function(c,i){return'<div class="card" onclick="oc('+i+')"><div class="card-top" style="background:'+c.color+'"></div><div class="card-body"><span class="ic">'+c.emoji+'</span>'+c.title+(c.has_hw?' <span class="bdg">Homework</span>':'')+'<div style="font-size:11px;opacity:.7;margin-top:4px">'+c.desc+'</div></div></div>'}).join("");
document.getElementById("g2").innerHTML=b.map(function(c,i){return'<div class="card" onclick="oc('+(i+10)+')"><div class="card-top" style="background:'+c.color+'"></div><div class="card-body"><span class="ic">'+c.emoji+'</span>'+c.title+'<div style="font-size:11px;opacity:.7;margin-top:4px">'+c.desc+'</div></div></div>'}).join("")
document.getElementById("hwCount").textContent=cs.reduce(function(n,c){return n+(c.has_hw?1:0)},0)}
function oc(idx){var c=cs[idx];document.querySelectorAll(".page").forEach(function(p){p.classList.remove("active")});var pg=document.getElementById("cp");pg.classList.add("active");
var tabs=c.has_hw?'<div class="tabs" id="tabs"><span class="tab active" onclick="st('+idx+',1)">\u{1f4d6} Knowledge</span><span class="tab" onclick="st('+idx+',2)">✏️ Homework</span></div>':'';
var pi=idx>0?'<span class="nav-btn" onclick="oc('+(idx-1)+')">◀ '+cs[idx-1].title+'</span>':'<span class="nav-btn dis">◀ None</span>';
var ni=idx<cs.length-1?'<span class="nav-btn" onclick="oc('+(idx+1)+')">'+cs[idx+1].title+' ▶</span>':'<span class="nav-btn dis">▶ None</span>';
pg.innerHTML='<div class="chapter-header" style="background:linear-gradient(135deg,'+c.color+','+c.color+'cc)"><span class="ic">'+c.emoji+'</span><h2>'+c.title+'</h2><div class="desc">'+c.desc+'</div></div><div class="breadcrumb"><span onclick="goHome()">Home</span><span class="sep">/</span><span>'+c.title+'</span></div>'+tabs+'<div class="content" id="cc"></div><div class="nav-bar">'+pi+ni+'</div>';st(idx,1);buildToc(idx)}
function st(idx,t){document.querySelectorAll(".tab").forEach(function(x){x.classList.remove("active")});var tb=document.getElementById("tabs");if(tb&&tb.querySelectorAll(".tab")[t-1])tb.querySelectorAll(".tab")[t-1].classList.add("active");var c=cs[idx],el=document.getElementById("cc");
if(t==2){var src=document.getElementById("hw-"+c.id);if(!src||!src.textContent.trim()){el.innerHTML='<p style="color:#888;text-align:center;padding:20px">No homework</p>';return}
try{el.innerHTML=marked.parse(src.textContent)}catch(e){el.innerHTML='<p style="color:red">Load failed</p>'}initQ();return}
var src=document.getElementById("md-"+c.id);if(!src||!src.textContent.trim()){el.innerHTML='<p style="color:red">Load failed</p>';return}
try{el.innerHTML=marked.parse(src.textContent)}catch(e){el.innerHTML=""}}
function initQ(){document.querySelectorAll(".q-ans").forEach(function(a,n){if(a.dataset.done)return;a.dataset.done="1";a.style.display="none";var b=document.createElement("button");b.className="q-btn";b.textContent="Show Answer "+(n+1);b.onclick=function(){if(a.style.display==="none"){a.style.display="block";b.textContent="Hide Answer "+(n+1)}else{a.style.display="none";b.textContent="Show Answer "+(n+1)}};a.parentNode.insertBefore(b,a)})};
function buildToc(idx){var src=document.getElementById("md-"+cs[idx].id);if(!src)return;var txt=src.textContent;var h2=[];var re=/^## (.+)$/gm;var m;while((m=re.exec(txt))!==null){h2.push(m[1].replace(/[*#`]/g,"").trim())}if(h2.length<2){document.getElementById("toc").innerHTML="<h4>TOC</h4><p style=font-size:11px;color:var(--sec)>No TOC</p>";return}
document.getElementById("toc").innerHTML="<h4>TOC</h4>"+h2.map(function(h){return'<a href="#" onclick="return sc(\''+h+'\')">'+h+'</a>'}).join("")}
function sc(h){var els=document.querySelectorAll(".content h2");for(var i=0;i<els.length;i++){if(els[i].textContent.trim()===h){els[i].scrollIntoView({behavior:"smooth",block:"start"});return false}}return false}
function toggleTheme(){var d=document.documentElement;if(d.getAttribute("data-theme")==="dark"){d.removeAttribute("data-theme");localStorage.setItem("dst","l");document.getElementById("themeBtn").textContent="\u{1f319}"}else{d.setAttribute("data-theme","dark");localStorage.setItem("dst","d");document.getElementById("themeBtn").textContent="☀️"}}
(function(){if(localStorage.getItem("dst")==="d"){document.documentElement.setAttribute("data-theme","dark");document.getElementById("themeBtn").textContent="☀️"}})();
window.onscroll=function(){var b=document.getElementById("backTop");if(document.body.scrollTop>300||document.documentElement.scrollTop>300)b.classList.add("show");else b.classList.remove("show")}
function scrollTop(){window.scrollTo({top:0,behavior:"smooth"})}
function openSearch(){var sp=document.getElementById("sp");sp.innerHTML='<div class="sr"><div style="margin-bottom:12px"><input type="text" id="sq" placeholder="Type to search..." style="width:100%;padding:10px 16px;border-radius:10px;border:1px solid var(--bor);font-size:15px;background:var(--card-bg);color:var(--text);outline:none" onkeyup="fsearch()" autofocus></div><div id="sr"></div></div>';sp.classList.add("open");setTimeout(function(){document.getElementById("sq").focus()},100)}
document.addEventListener("keydown",function(e){if(e.key==="Escape")document.getElementById("sp").classList.remove("open")})
function fsearch(){var q=document.getElementById("sq").value.trim().toLowerCase();if(!q){document.getElementById("sr").innerHTML="";return}
var all=[];cs.forEach(function(ch,i){["md-","hw-"].forEach(function(p){var s=document.getElementById(p+ch.id);if(!s)return;var t=s.textContent;var idx=t.toLowerCase().indexOf(q);if(idx<0)return;var ss=t.substring(Math.max(0,idx-20),Math.min(t.length,idx+q.length+30));if(idx>20)ss="..."+ss;if(idx+q.length+30<t.length)ss=ss+"...";all.push({ci:i,pref:p,title:ch.emoji+" "+ch.title,ss:ss})})});
if(!all.length){document.getElementById("sr").innerHTML='<p style="color:#888;padding:10px">No results</p>';return}
document.getElementById("sr").innerHTML=all.map(function(r){var re=new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi");var hs=r.ss.replace(re,function(m){return"<mark>"+m+"</mark>"});return'<div class="si" onclick="showSearch('+r.ci+",'"+r.pref+"')"+'"><div class="st">'+r.title+(r.pref==="hw-"? ' <span style="background:#fce4ec;color:#c62828;font-size:10px;padding:1px 6px;border-radius:6px">HW</span>':'')+'</div><div class="ss">'+hs+"</div></div>"}).join("")}
function showSearch(idx,pref){document.getElementById("sp").classList.remove("open");oc(idx);if(pref==="hw-"&&cs[idx].has_hw)st(idx,2)}
renderHome();
</script>
</body>
</html>
"""
    html += js_code

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(html)

    file_size = os.path.getsize(OUTPUT_FILE)
    print(f"\nDone! Output: {OUTPUT_FILE} ({file_size/1024:.0f}KB)")

if __name__ == "__main__":
    build_html()
