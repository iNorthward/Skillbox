#!/usr/bin/env python3
"""从 zk 技能的文件生成离线网页 zk-生成器.html。改了技能内容后重跑一次即可，网页不单独维护规则文字。"""
import json, re
from base64 import b64encode
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE / "zk"
icon = "data:image/png;base64," + b64encode((HERE / "assets/skillbox.png").read_bytes()).decode("ascii")

def body(p):
    t = (SK / p).read_text(encoding="utf-8")
    return re.sub(r"^---\n.*?\n---\n", "", t, flags=re.S).strip()

core = body("SKILL.md")
# 网页独立版不需要「怎么用」那一节里的 $ARGUMENTS 占位
core = core.replace("本次参数：$ARGUMENTS（这里没被替换的话，就看我这条消息里命令后面的文字）", "").replace("\n\n\n", "\n\n")
files = {
    "core": core,
    "discuss": body("stages/discuss.md"),
    "finalize": body("stages/finalize.md"),
    "check": body("stages/check.md"),
    "develop": body("stages/develop.md"),
    "review": body("stages/review.md"),
    "handoff": body("stages/handoff.md"),
    "models": body("models.md"),
}
stages = [
    {"k": "讨论", "tip": "从一句想法聊到可拍板，只读", "cards": ["discuss"], "fields": ["note"]},
    {"k": "定稿", "tip": "给同事看的终版，或给 AI 的开工单", "cards": ["finalize"], "fields": ["note", "basis"]},
    {"k": "检查", "tip": "开工前一次列齐授权和缺口，只读", "cards": ["check"], "fields": ["note", "basis", "grant", "forbid", "model"]},
    {"k": "开工", "tip": "按授权持续推进到验收", "cards": ["check", "develop", "models"], "fields": ["note", "basis", "grant", "forbid", "model"]},
    {"k": "进度", "tip": "只是问问，答完继续", "cards": [], "fields": []},
    {"k": "复核", "tip": "从需求反查实现和证据", "cards": ["review"], "fields": ["note", "basis"]},
    {"k": "交接", "tip": "收尾，留一个接手入口", "cards": ["handoff"], "fields": ["note"]},
]

html = r"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:">
<title>Skillbox · zk 命令生成器</title>
<link rel="icon" href="__ICON__" type="image/png">
<style>
:root{--bg:#f7f7f5;--card:#fff;--ink:#1d1d1f;--sub:#6b6b70;--line:#e3e3e0;--acc:#2f5bd3;--accbg:#eaf0ff}
@media (prefers-color-scheme:dark){:root{--bg:#161618;--card:#202023;--ink:#ececef;--sub:#a0a0a8;--line:#333338;--acc:#8aa8ff;--accbg:#253052}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif}
main{max-width:1080px;margin:0 auto;padding:24px 16px 48px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:20px}
@media (max-width:820px){main{grid-template-columns:1fr}}
header{grid-column:1/-1;display:flex;align-items:center;gap:14px}
header img{border-radius:21%}
h1{margin:0;font-size:22px;line-height:1.35}.lead{margin:4px 0 0;color:var(--sub);font-size:14px}
@media (max-width:540px){header{align-items:flex-start;gap:10px}header img{width:38px;height:38px}h1{font-size:19px}}
section{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px}
h2{font-size:14px;margin:0 0 10px;color:var(--sub);font-weight:600}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px;margin-bottom:16px}
button.opt{all:unset;cursor:pointer;border:1px solid var(--line);border-radius:10px;padding:8px 10px}
button.opt b{display:block}button.opt span{font-size:12px;color:var(--sub)}
button.opt[aria-pressed=true]{border-color:var(--acc);background:var(--accbg)}
button.opt:focus-visible,textarea:focus-visible,.btn:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
label{display:block;font-size:13px;color:var(--sub);margin:10px 0 4px}
textarea{width:100%;min-height:58px;resize:vertical;border:1px solid var(--line);border-radius:8px;padding:8px;background:transparent;color:inherit;font:inherit}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.btn{all:unset;cursor:pointer;padding:7px 14px;border-radius:8px;background:var(--acc);color:#fff;font-weight:600}
.btn.ghost{background:transparent;color:var(--acc);border:1px solid var(--acc)}
pre{white-space:pre-wrap;word-break:break-word;margin:0;font:13px/1.6 ui-monospace,Menlo,monospace;max-height:62vh;overflow:auto}
.note{font-size:12px;color:var(--sub);margin-top:10px}
details{margin-top:14px}summary{cursor:pointer;color:var(--sub);font-size:13px}
#toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:6px 14px;border-radius:8px;opacity:0;transition:.2s}
#toast.on{opacity:1}
</style></head><body><main>
<header>
<img src="__ICON__" width="52" height="52" alt="">
<div><h1>Skillbox · zk 命令生成器</h1>
<p class="lead">选一个阶段，补充任务细节，复制给助手。没装 zk 也可以生成完整提示词。</p></div>
</header>
<section aria-label="填写">
<h2>1. 这次做哪一步</h2><div class="grid" id="stages"></div>
<h2>2. 发给哪个工具</h2><div class="grid" id="tools"></div>
<div id="fields"></div>
<div class="row"><button class="btn ghost" id="clear">清空本页</button></div>
<p class="note">空白项会省略。本页离线运行，填写的内容会保存在当前浏览器中。请勿填写口令或密钥，共用电脑上用完请清空本页。</p>
</section>
<section aria-label="结果">
<h2>3. 复制这段</h2><pre id="out"></pre>
<div class="row"><button class="btn" id="copy">复制</button><button class="btn ghost" id="save">保存为 Markdown</button></div>
<p class="note" id="hint"></p>
<details><summary>看看这个阶段的完整规则</summary><pre id="rules"></pre></details>
</section></main><div id="toast" role="status"></div>
<script>
'use strict';
const F=__FILES__, S=__STAGES__;
const TOOLS=[
 {k:'cmd',b:'Claude / Grok / Cursor',t:'技能已装好，发短命令'},
 {k:'codex',b:'Codex',t:'技能已装好，用 $zk'},
 {k:'full',b:'没装技能的地方',t:'网页聊天等，带上全部规则'}];
const LABEL={note:'补充说明（这次的目标、范围或想强调的事）',basis:'依据（定案文件路径，或「按当前对话」）',grant:'本轮授权（只限本任务、本环境）',forbid:'禁止事项 / 红线',model:'本次模型（不填则按项目规则、本机 ~/.zk/模型.md 或默认）'};
const st={stage:'检查',tool:'cmd',v:{}};
try{Object.assign(st,JSON.parse(localStorage.getItem('zk-page')||'{}'))}catch(e){}
const $=id=>document.getElementById(id);
function opts(box,list,key){box.innerHTML='';for(const o of list){const b=document.createElement('button');b.className='opt';b.type='button';
 b.innerHTML='<b></b><span></span>';b.firstChild.textContent=o.b||o.k;b.lastChild.textContent=o.t||o.tip;
 b.setAttribute('aria-pressed',st[key]===o.k);b.onclick=()=>{st[key]=o.k;draw()};box.appendChild(b)}}
function cur(){return S.find(s=>s.k===st.stage)||S[0]}
function extras(){const s=cur(),L=[];for(const f of s.fields){const v=(st.v[f]||'').trim();if(v)L.push((f==='note'?'':LABEL[f].replace(/（.*）/,'')+'：')+v)}return L}
function build(){const s=cur(),ex=extras();
 if(st.tool!=='full'){const head=(st.tool==='codex'?'$zk ':'/zk ')+s.k;return ex.length?head+'\n'+ex.join('\n'):head}
 const parts=['以下是本次任务要遵循的工作规则（来自「重任务总控」技能）。当前阶段：'+s.k+'。',F.core];
 for(const c of s.cards)parts.push(F[c]);
 if(s.k==='进度')parts.push('## 回答进度'+F.develop.split('## 回答进度')[1]);
 if(ex.length)parts.push('## 本次补充\n\n'+ex.join('\n'));
 return parts.join('\n\n---\n\n')}
function draw(){opts($('stages'),S,'stage');opts($('tools'),TOOLS,'tool');
 const s=cur(),box=$('fields');box.innerHTML='';
 for(const f of s.fields){const l=document.createElement('label');l.textContent=LABEL[f];l.htmlFor='f-'+f;
  const t=document.createElement('textarea');t.id='f-'+f;t.value=st.v[f]||'';t.oninput=()=>{st.v[f]=t.value;out()};box.append(l,t)}
 out()}
function out(){$('out').textContent=build();const s=cur();
 $('rules').textContent=[F.core].concat(s.cards.map(c=>F[c])).join('\n\n---\n\n');
 $('hint').textContent=st.tool==='full'?'完整版约 '+build().length+' 字，适合没装技能的地方。':'技能会自己读这一阶段的规则卡，这里只发命令和补充。';
 localStorage.setItem('zk-page',JSON.stringify(st))}
function toast(m){const t=$('toast');t.textContent=m;t.classList.add('on');setTimeout(()=>t.classList.remove('on'),1400)}
$('copy').onclick=async()=>{const txt=build();try{await navigator.clipboard.writeText(txt)}catch(e){const a=document.createElement('textarea');a.value=txt;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove()}toast('已复制')};
$('save').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([build()],{type:'text/markdown'}));a.download='zk-'+cur().k+'.md';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};
$('clear').onclick=()=>{st.v={};draw();toast('已清空')};
draw();
</script></body></html>"""
html = (html.replace("__ICON__", icon)
            .replace("__FILES__", json.dumps(files, ensure_ascii=False))
            .replace("__STAGES__", json.dumps(stages, ensure_ascii=False)))
output = HERE / "zk-生成器.html"
output.write_text(html, encoding="utf-8")
print("已生成", output, output.stat().st_size, "字节")
