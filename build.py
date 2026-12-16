#!/usr/bin/env python3
"""Rebuild the static CSC6001 reader from Markdown. Requires Python 3.9+ and Pandoc 3."""
import re, os, subprocess, shutil, sys, json, html, collections, zipfile
from pathlib import Path
from html import escape as e
os.chdir(Path(__file__).resolve().parent)
D=Path('docs')
C=Path('content')
D.mkdir(exist_ok=True)
for f in Path('assets').glob('*'):
    if f.suffix in {'.svg','.css','.js','.png'}: shutil.copyfile(f,D/f.name)
for f in (C/'figures').glob('*.svg'):
    (D/'figures').mkdir(exist_ok=True)
    shutil.copyfile(f,D/'figures'/f.name)
(D/'.nojekyll').write_text('')
pages=dict(zip([*range(1,10),*range(11,18),*range(19,26)],[40,32,32,32,50,31,34,40,19,34,44,34,29,27,32,6,45,29,29,30,43,33,7]))
nums=[n for n in pages if (C/f'lecture-{n}.md').exists()]
preview='--preview' in sys.argv
if not preview: assert len(nums)==23
site={}
frags=[]
search=[]
def md(s):
    s=re.sub(r'\{\\rm (\w+)\}',r'{\\mathrm{\1}}',s)
    if not s.strip():return ''
    frags.append(s.strip())
    return f'@@BODY{len(frags)-1}@@'
def sections(path):
    chunks=re.split(r'^## +',path.read_text().strip(),flags=re.M)
    items=[]
    for chunk in chunks[1:]:
        line,body=chunk.strip().split('\n',1)
        items.append([*[v.strip() for v in line.split(' | ')],body.strip()])
    return chunks[0].strip(),items
def link(h,t,c=''):
    return f'<a href="{e(h)}" class="{c}">{t}</a>'
def navlinks(hs,c='jump',label='快速跳转'):
    return f'<nav aria-label="{label}" class="{c}">'+''.join(link(h,t) for h,t in hs)+'</nav>'
def rel(ls):
    return ' · '.join(link(f'lecture-{n}.html','L'+str(n)) for n in ls.split(',') if n.strip().isdigit() and int(n) in nums)
def up(t='本讲目录',a='top',extra=''):
    return '<nav class="up">'+extra+link('#'+a,'↑ '+t)+link('index.html','总目录')+'</nav>'
def page(file,title,cls,body):
    navi=''.join('<a href="'+f+'.html"'+(' aria-current="page"' if f==file else '')+'>'+t+'</a>' for f,t in [('index','总目录'),('topics','知识点'),('exercises','习题'),('final-2022','真题')])
    logo='<svg width="28" height="25" viewBox="0 0 28 25" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.9"><path d="M14 6v4L5 16M14 10l9 6"/><circle cx="5" cy="19" r="3.5"/><circle cx="23" cy="19" r="3.5"/><circle fill="currentColor" cx="14" cy="4" r="3"/></g></svg>'
    site[file+'.html']=f'''<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
<meta name="color-scheme" content="only light"><meta name="robots" content="noindex,noarchive">
<title>{e(title)} · CSC6001</title>
<link rel="stylesheet" href="reader.css">
<link id="compact" rel="stylesheet" href="compact.css" media="screen and (max-width: 360px)">
<script>if(new URLSearchParams(location.search).get('view')==='compact')document.getElementById('compact').media='screen'</script>
{'<script src="search.js" defer></script>' if file=='topics' else ''}<script src="reader.js" defer></script></head>
<body class="{cls}" id="top"><header><div class="bar"><a class="brand" href="index.html" aria-label="算法分析总目录">{logo}<span>CSC6001</span></a><nav aria-label="主要导航">{navi}</nav></div></header>
<main class="reader">{body}</main></body></html>'''
def lead(t,sub):
    return f'<div class="lead"><h1>{t}</h1><span class="intro">{sub}</span><button id="toggle-answers" type="button" hidden>隐藏解答</button></div>'
def proof(p,op=False,label='证明',en='Proof'):
    if not p:return ''
    return f'<details class="proof"{" open" if op else ""}><summary><b>展开{label}</b><b>收起{label}</b> <span lang="en">{en}</span></summary><div lang="en">{md(p)}</div></details>'
def idx(group,tag,kind,label,href,body):
    search.append((group,tag,kind,label,href,body))
extras={'drill':'专题短答','classic':'经典例题','mock-a':'模拟卷 A','mock-b':'模拟卷 B','mock-c':'模拟卷 C','mock-quiz':'Quiz 1 模拟'}
def practice():
    return navlinks([(k+'.html',t) for k,t in extras.items()],'jump practice','自编练习')
related=json.loads((C/'related.json').read_text())
catalog={n:sections(C/f'lecture-{n}.md')[1] for n in nums}
def knowledge(num,ls):
    if num not in related:return rel(ls)
    n,i=related[num]
    if n not in catalog:return rel(ls)
    zh=catalog[n][i-1][2]
    anchor=link(f'lecture-{n}.html#t{i}',e(f'L{n}.{i:02d} {zh}'))
    other=rel(','.join(x for x in ls.split(',') if x!=str(n)))
    return anchor+(' · '+other if other else '')
exmaps=collections.defaultdict(list)
excounts={}
def exercise_page(slug,files,name):
    official=slug=='exercises'
    allq=[]
    intros={}
    for f in files:
        pre,rows=sections(f)
        for num,title,lec,pg,body in rows:
            q,sol=re.split(r'^### Solution\s*$',body,maxsplit=1,flags=re.M)
            a=re.sub('[^a-z0-9]+','-',num.lower()).strip('-')
            if not official:g=name
            elif num.startswith('A'):g='作业 '+num[1]
            else:g='L'+re.search(r'\d+',num).group()
            if pre:intros[g]=pre
            if official and g.startswith('L'):
                exmaps[int(g[1:])].append((a,num,title,pg))
            allq.append((g,a,num,title,lec,pg,q,sol))
    assert len({r[1] for r in allq})==len(allq),[r[1] for r in allq]
    excounts[slug]=len(allq)
    groups={}
    for g,a,num,*_ in allq:groups.setdefault(g,[]).append((a,num))
    raw=sum(g.startswith('L') for g,*_ in allq)
    desc=f'课堂 {raw} 题 · 作业 {len(allq)-raw} 题' if official else f'自编练习 · {len(allq)} 题'
    if official:excounts['class']=raw
    body=lead(name,desc)
    if official:
        body+='<div class="micro">课堂题与作业原题连续排列。图表按原数据重绘或转写，页码对应各自 PDF。'+link('#extra','自编加练 ↓')+'</div>'
    else:body+='<p class="micro">自编复习材料 · 题目与解析均来自配套练习稿，分值仅供自测。'+link('exercises.html','回课堂与作业')+'</p>'
    if len(allq)>35:
        body+='<form class="quick" hidden><input aria-label="跳转题号" placeholder="'+('题号，如 L25 Q3、A3 Q2' if official else '输入题号')+'"><button>跳转</button><output aria-live="polite"></output></form>'
    if official:
        shortcuts=[('#'+pairs[0][0],g) for g,pairs in groups.items() if g in ('L9','L17','L25') or g.startswith('作业')]
        body+=navlinks(shortcuts,'jump shortcuts','习题课与作业')
    if len(allq)>35:
        body+='<select class="picker" aria-label="选择题号"><option value="">按题号跳转…</option>'+''.join(f'<option value="{a}">{e(num+" · "+t)}</option>' for g,a,num,t,*_ in allq)+'</select>'
    if len(allq)>35:body+='<details class="numbers-menu"><summary>展开全部题号</summary>'
    body+='<nav class="jump exjump" aria-label="题号跳转">' 
    for g,pairs in groups.items():
        for a,num in pairs:body+=link('#'+a,e(num))
    body+='</nav>'
    if len(allq)>35:body+='</details>'
    prev=''
    for g,a,num,t,ls,pg,q,ans in allq:
        if g!=prev:
            if official:body+=f'<h2 id="group-{a}">'+('Lecture '+g[1:] if g.startswith('L') else g)+'</h2>'
            if g in intros:body+='<div class="common">'+md(intros[g])+'</div>'
            prev=g
        lab=('课堂原题' if g.startswith('L') else '作业原题') if official else '自编题'
        src='AI 解答' if g.startswith('L') else ('作业解法整理 · AI 补充推导' if official else '配套解析 · 自编')
        if official and g.startswith('L') and '课件' in ans: src='课件对照 · AI 解析'
        caption='PDF p. '+pg+' · ' if pg!='—' else ''
        if 'AI 还原题意' in q:lab='课件原图 · AI 还原'
        dest=knowledge(num,ls) if official else rel(ls)
        orig=f'{lab} · {caption}{dest}'
        body+=f'<article id="{a}"><h2><span class="num">{e(num)}</span>　{e(t)}</h2><div class="micro">{orig}</div><div class="prompt">{md(q)}</div><div class="answer"><strong class="answer-label">{src}</strong>{md(ans)}</div>'+up('题号','top',link('lecture-'+ls.split(',')[0]+'.html','回本讲') if int(ls.split(',')[0]) in nums else '')+'</article>'
        idx((g+' · 课堂题' if g.startswith('L') else g),num,'课堂题' if g.startswith('L') else ('作业' if official else '自编'),t,slug+'.html#'+a,q+' '+ans)
    body+='<h2 id="extra">自编加练</h2>'+practice()+up('题号')
    page(slug,name,'exercises',body)
exercise_page('exercises',sorted(C.glob('ex-in*.md'))+sorted(C.glob('ex-a*.md')),'全部习题')
for slug,t in extras.items():exercise_page(slug,[C/(slug+'.md')],t)
# Full final, with the shared statement printed only once per major question.
head,qs=sections(C/'final-2022.md')
b=lead('2022 期末卷','6 题 · 17 问')+navlinks([('#q'+n,f'<b>{n}</b>{t}') for n,t,*_ in qs],'local')
b+='<div class="paper-info">'+e(head[2:]).replace('\n\n','<br>')+'<br>闭卷 · 110 分钟 · 100 分 · 原题按卷面转录，短答与详解由 AI 编写，无官方答案。</div>'
parts=score=0
for n,t,marks,pg,ls,s in qs:
    split=re.split(r'^### (\d+)\s*\n',s,flags=re.M); score+=int(marks)
    b+=f'<article id="q{n}"><h2>{n} · {t}</h2><div class="score">{marks} 分 · PDF p. {pg} · {rel(ls)}</div>'
    b+=navlinks([('#q'+n+'-'+i,'('+i+')') for i in split[1::2]],'parts')
    b+='<div class="prompt" lang="en"><strong class="prompt-label">Original Question</strong>'+md(split[0])+'</div>'
    for i,item in zip(split[1::2],split[2::2]):
        parts+=1
        question,answers=item.split('#### Short')
        short,detail=answers.split('#### Detail')
        q,_,cor=question.partition('#### Correction')
        aid='q'+n+'-'+i
        b+=f'<section id="{aid}" class="steps"><div class="prompt" lang="en">'+md(q)+'</div><div class="answer">'
        if cor:b+='<div class="correction"><strong>Correction</strong>'+md(cor)+'</div>'
        b+='<strong class="answer-label">Short Answer</strong><div lang="en">'+md(short)+'</div>'+proof(detail,False,'详解','Detailed Solution')+'</div></section>'
        idx('2022 期末卷','2022 Q'+n+'('+i+')','真题',t,'final-2022.html#'+aid,split[0]+' '+item)
    b+=up('试卷目录','top',link('#q'+n,'第 '+n+' 题'))+'</article>'
assert parts==17 and score==100
page('final-2022','2022 期末卷','exam',b)
# Chapter pages
lecturestats={}
for k,n in enumerate(nums):
    h,rows=sections(C/f'lecture-{n}.md')
    cn,en=h.splitlines()[0][2:].split(' | ')
    title=f'Lecture {n} · {cn}'
    b=f'<div class="kicker">CSC6001 · Lecture {n:02d}</div><h1>{e(cn)}</h1><div class="micro">{e(en)} · {pages[n]} 页</div>'
    if n==17:b+='<p class="notice">原讲义标为 incomplete。现有 6 页，含三题，证明与解法为补充。</p>'
    if n==25:b+='<p class="micro">2022、2023 年博士资格考试选题。封面未逐题标年份。</p>'
    b+='<nav class="links" aria-label="本讲目录">'+''.join(link(f'#t{i}',f'<b>{i:02d}</b> {e(r[2])}') for i,r in enumerate(rows,1))+'</nav>'
    if exmaps[n]:b+='<div class="micro">对应原题</div>'+navlinks([('exercises.html#'+a,e(num)) for a,num,*_ in exmaps[n]])
    b+='<section><div class="toolbar"><span>课件要点 · AI 整理与补证</span>'
    if any('### Proof' in r[-1] for r in rows):b+='<button hidden class="all" data-caption="全部证明">展开全部证明</button>'
    b+='</div>'
    proofs=opened=algo=0
    for i,(kind,eng,zh,pg,src) in enumerate(rows,1):
        text,sep,pr=src.partition('### Proof')
        op=pr.startswith(' open')
        if op:pr=pr[5:]
        if sep:
            assert pr.strip()
            proofs+=1
            opened+=op
        algo+=int('Algorithm' in kind)
        b+=f'<article id="t{i}"><div class="meta"><strong>{e(kind)}</strong> · PDF p. {e(pg)}</div><h3><span class="num">{i:02d}</span>　{e(zh)} <span class="en" lang="en">{e(eng)}</span></h3>'+md(text)+proof(pr,op)
        associated=[link('exercises.html#'+re.sub('[^a-z0-9]+','-',key.lower()).strip('-'),e(key)) for key,point in related.items() if point==[n,i]]
        if associated:b+='<div class="micro">对应习题　'+' · '.join(associated)+'</div>'
        b+=up()+'</article>'
        idx(title,f'L{n}.{i:02d}',kind,f'{zh} · {eng}',f'lecture-{n}.html#t{i}',f'Lecture {n} 第{n}讲 L{n}.{i} {cn} {en} p{pg} {src}')
    lecturestats[n]=dict(title=cn,entries=len(rows),proofs=proofs,opened=opened,algorithms=algo,pages=pages[n])
    b+='</section><nav class="turn">'+(link(f'lecture-{nums[k-1]}.html','‹ 上一讲') if k else '<span></span>')+link('index.html','总目录')+(link(f'lecture-{nums[k+1]}.html','下一讲 ›') if k+1<len(nums) else '<span></span>')+'</nav>'
    page(f'lecture-{n}',title,'lecture',b)
def total(key):return sum(row[key] for row in lecturestats.values())
# A cross-lecture reference. Keep the lecture numbering and topic counts intact.
nphead,nprows=sections(C/'np.md')
np_title,np_intro=nphead.split('\n',1)
np_title=np_title.split('｜',1)[1]
np_tabs=['归约表','问题定义','图题互转','数值归约','逻辑与图','路线图','Karp 21 题','证明模板']
assert len(nprows)==len(np_tabs)
b=f'<div class="kicker">CSC6001 · Lecture 12–14</div><h1>{e(np_title)}</h1>'
b+=navlinks([(f'#s{i}',t) for i,t in enumerate(np_tabs,1)],'local','速查目录')
b+='<div class="micro">'+md(np_intro)+'</div>'
for i,(title,body) in enumerate(nprows,1):
    b+=f'<section id="s{i}"><h2>{e(title)}</h2>'+md(body)+up('速查目录')+'</section>'
    idx('NP 速查 · 讲义 12–14',f'NP.{i:02d}','速查',title.split('、',1)[-1],f'np.html#s{i}',np_title+' '+np_tabs[i-1]+' '+body)
page('np',np_title,'np',b)
# Search index, ordered by source. Only the search page loads the full-text data.
grouped=collections.defaultdict(list)
for g,tag,kind,label,url,src in search:grouped[g].append((tag,kind,label,url,src))
gnames=sorted(grouped,key=lambda x:0 if x.startswith('Lecture ') else 1)
b='<h1>知识点索引</h1><div class="search" hidden><input type="search" id="filter" placeholder="中文、English、L16、A3 Q2…" aria-label="搜索全站"><select aria-label="筛选类型" id="type"><option value="">全部内容</option>'
for x in ['讲义','证明','算法','定义','课堂题','作业','真题','自编','速查']:b+=f'<option>{x}</option>'
b+='</select><button id="clear" type="button">清空</button></div><div class="micro" aria-live="polite" id="hit"></div>'
b+=navlinks([('#s'+str(i),'L'+str(nums[i]) if i<len(nums) else g.split(' ·')[0]+(' 题' if '课堂' in g else '')) for i,g in enumerate(gnames)])
texts=[]
for i,g in enumerate(gnames):
    b+=f'<section class="set" id="s{i}"><h2>{e(g)}</h2>'
    for tag,kind,label,url,src in grouped[g]:
        types=kind
        if i<len(nums):
            types='讲义'+(' 证明' if '### Proof' in src else '')+(' 算法' if 'Algorithm' in kind else '')+(' 定义' if 'Definition' in kind else '')
        b+=f'<a class="topic" href="{e(url)}" data-k="{e(types)}"><span>{e(tag)}</span><div>{e(label)}<small>{e(kind)}</small></div></a>'
        texts.append(' '.join([g,tag,kind,label,src]).lower())
    b+=up('搜索')+'</section>'
page('topics','知识点索引','topics',b)
(D/'search.js').write_text('window.corpus='+json.dumps(texts,ensure_ascii=False,separators=(',',':'))+';\n')
b='<div class="lead"><h1>算法分析</h1><span class="sub">Analysis of Algorithms</span></div>'
b+=f'''<div class="intro">{len(nums)} 讲 · {total('entries')} 个知识点 · {total('proofs')} 份英文证明与推导</div>
<div class="choices">
<a class="primary" href="exercises.html">全部习题 <b>{excounts['exercises']} 题 →</b></a>
<a class="secondary" href="topics.html">知识点索引 <b>→</b></a>
<a class="secondary paper-link" href="final-2022.html">2022 期末卷 <b>→</b></a>
<a class="secondary" href="#practice">自编加练 <b>197 题 ↓</b></a>
<a class="secondary np-link" href="np.html">NP 问题定义与归约速查 <b><span>L12–14　</span>→</b></a></div>
<div class="gridhead"><span>分讲目录</span><span>知识点</span><span>证明</span><span>PDF 页数</span></div>'''
for n,r in lecturestats.items():
    b+=f'''<div class="lecture-row"><a class="lecture-title" href="lecture-{n}.html"><strong class="lecno"><span>Lecture </span>{n:02d}</strong><span>{e(r['title'])}</span><span class="arrow" aria-hidden="true">›</span></a>'''
    for key in ['entries','proofs','pages']:b+=f'<span class="count">{r[key]}</span>'
    b+='</div>'
b+='<h2 id="practice">自编加练</h2>'+practice()+'<div id="scope">'+md((C/'scope.md').read_text())+'</div>'+up('顶部')
page('index','算法分析 · 总目录','home',b)
# Convert fragments together so that the build needs very few Pandoc processes.
marker='<div data-cut="6001"></div>'
compiled=[]
for start in range(0,len(frags),120):
    batch=frags[start:start+120]
    data=('\n\n'+marker+'\n\n').join(batch)
    result=subprocess.run(['pandoc','-f','markdown-smart-auto_identifiers-implicit_figures-fancy_lists+tex_math_single_backslash','--mathml','--wrap=none','--syntax-highlighting=none','-t','html5'],input=data,text=True,capture_output=True,check=True)
    if result.stderr:
        print(result.stderr[:3500],file=sys.stderr)
        if not preview: raise ValueError("Pandoc warning")
    blocks=re.split(r'<div data-cut="6001">\s*</div>',result.stdout)
    assert len(blocks)==len(batch),(len(blocks),len(batch),result.stdout[:400])
    compiled.extend(x.strip() for x in blocks)
for f,s in site.items():
    code=re.sub('@@BODY([0-9]+)@@',lambda m:compiled[int(m[1])],s)
    code=re.sub(r'<annotation encoding="application/x-tex">.*?</annotation>','',code,flags=re.S)
    code=re.sub(r'<colgroup>.*?</colgroup>','',code,flags=re.S)
    code=re.sub(r'<p><strong>Correction(.*?)</p>',r'<p class="correction"><strong>Correction\1</p>',code)
    (D/f).write_text(code)
stats=dict(lectures=lecturestats,pages=total('pages'),topics=total('entries'),proofs=total('proofs'),defaultOpen=total('opened'),exercises=excounts,finalParts=parts,files=len(site),search=len(texts),math=sum(x.count('<math ') for x in compiled))
Path('coverage.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False))
print({k:v for k,v in stats.items() if k!='lectures'})
if not preview:
    assert excounts['exercises']-excounts['class']==17 and sum(excounts[k] for k in extras)==197
    assert len(related)==excounts['exercises']
    for filename in site:
        if re.search(r'<span class="math (inline|display)"|<merror|@@BODY',(D/filename).read_text()):
            raise ValueError('Unrendered formula in '+filename)

