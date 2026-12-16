// Run after build.py with Playwright installed. Pass a deployed URL for live checks.
const chromium=require('playwright')[process.env.ENGINE||'chromium'],fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const root=process.argv[2]||pathToFileURL(path.resolve('docs')+'/').href;
const dest=process.env.CHECK_DIR||'checks';
fs.mkdirSync(dest,{recursive:true});
const files=fs.readdirSync('docs').filter(f=>f.endsWith('.html'));
const widths=(process.env.WIDTHS||'162,198,216,375,1280').split(',').map(Number);
const errors=[],report=[],smalls=[];
const check=(cond,msg)=>{if(!cond)errors.push(msg)};
check(files.includes('np.html'),'missing NP reference page');
async function idle(p){await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))))}
(async()=>{
 const browser=await chromium.launch({headless:true});
 let todo=files.slice(),total=0;
 const ids={},links=[];
 async function run(){
   const p=await browser.newPage();
   p.on('pageerror',e=>errors.push([p.url(),String(e)]));
   p.on('requestfailed',req=>errors.push(['request',req.url()]));
   while(todo.length){
     const file=todo.shift();
     await p.setViewportSize({width:widths[0],height:740});
     let res=await p.goto(root+file,{timeout:45000});
     if(!root.startsWith('file:')&&(!res||!res.ok()))errors.push([file,res?.status()]);
     await idle(p);
     const init=await p.evaluate(()=>({
       id:[...document.querySelectorAll('[id]')].map(el=>el.id),
       links:[...document.links].map(a=>a.getAttribute('href')),
       latex:(document.body.textContent.match(/(?:\\[a-zA-Z]{2,}|\\[\[\](]|\$\$|@@BODY|[`]{2}|(?:\*\*[^*\n]{1,45}\*\*))/g)||[]).slice(0,10),
       images:[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src),
       main:!!document.querySelector('main'), math:document.querySelectorAll('math[display]').length
     }));
     ids[file]=new Set(init.id);
     check(ids[file].size===init.id.length,[file,'duplicate ids']);
     if(init.latex.length||init.images.length||!init.main)errors.push([file,'markup',init.latex,init.images]);
     for(const target of init.links)links.push([file,target]);
     if(file==='np.html'){
       const sections=init.id.filter(id=>/^s\d+$/.test(id));
       check(sections.length===8,[file,'section count',sections]);
       for(let i=1;i<=8;i++){
         const id='s'+i;
         check(ids[file].has(id)&&init.links.includes('#'+id),[file,'section anchor',id]);
       }
       const tables=await p.locator('main table').count();
       // Count original MathML only, excluding cloned headers in stacked tables.
       const math=await p.locator('main math[display]').evaluateAll(nodes=>nodes.filter(m=>!m.closest('strong.key')).length);
       check(tables===6,[file,'tables',tables]);
       check(math>=190,[file,'original equations',math]);
       const forbidden=init.links.filter(h=>/\.pdf(?:[?#]|$)|^\s*(?:[a-z][a-z\d+.-]*:|\/\/)/i.test(h));
       check(!forbidden.length,[file,'PDF or external links',forbidden]);
     }
     for (let w of widths){
       await p.setViewportSize({width:w,height:740});await idle(p);
       if(['index','lecture-19','exercises','final-2022','topics','np'].includes(file.split('.')[0])&&[162,375,1280].includes(w))await p.screenshot({path:path.join(dest,file+'-'+w+'.png')});
       let pre=await p.evaluate(()=>document.documentElement.scrollWidth);
       if(pre>w)errors.push([file,w,'initial',pre]);
       if(w===widths[0]){
         const all=p.locator("button.all");
         if(await all.count()){
           await all.click();
           if(!await p.locator('details.proof[open]').count())await all.click();
           check(await p.locator('details.proof:not([open])').count()===0,[file,'open']);
           await all.click();
           check(await p.locator('details.proof[open]').count()===0,[file,'close']);
           await all.click();
         }
         const hide=p.locator('#toggle-answers');
         if(await hide.count()){
           check(!(await p.locator('.answer[hidden]').count()),[file,'default']);
           await hide.click();
           check(!await p.locator('.answer:not([hidden])').count(),[file,'hide']);
           await hide.click();
           check(!await p.locator('.answer[hidden]').count(),[file,'show']);
         }
         if(file==='final-2022.html'){
           check(await p.locator('details').count()===17&&!(await p.locator('details[open]').count()),'details default');
           const first=p.locator('summary').first();await first.click();check(await p.locator('details[open]').count()===1,'independent');await first.click();
           await p.evaluate(()=>document.querySelectorAll('details').forEach(x=>x.open=true));
         }
         await idle(p);
       }
       let box=await p.evaluate(()=>{
         const width=innerWidth, st=getComputedStyle(document.querySelector('main'));
         const offenders=[...document.querySelectorAll('math,pre,table,th,td,main,p,li,img,a,h1,h2,h3,summary,button,code')].filter(el=>{
            if (el.closest('.math-source')||!el.getClientRects().length)return false;
            let r=el.getBoundingClientRect();return r.right>width+.25||r.left<-.25;
         }).slice(0,6).map(el=>[el.tagName,el.textContent.slice(0,52),Math.round(el.getBoundingClientRect().right),el.closest('article')?.id]);
         const tiny=[...document.querySelectorAll('.math-line math[style]')].filter(m=>parseFloat(getComputedStyle(m).fontSize)<8).map(m=>[m.closest('article')?.id,m.textContent.slice(0,95),m.style.fontSize]);
         return {w:document.documentElement.scrollWidth,fontsize:st.fontSize,lineheight:st.lineHeight,margin:st.marginLeft,offenders,tiny};
       });
       if(box.offenders.length||box.w>w)errors.push([file,w,box.w,box.offenders]);
       if(box.tiny.length)smalls.push([file,w,box.tiny]);
       check(Math.abs(parseFloat(box.fontsize)-(w<=360?10.8:14))<.01,[w,file,box.fontsize]);
       if(w<=360)check(box.margin==='4px'&&Math.abs(parseFloat(box.lineheight)-13.5)<.1,[w,file,box]);
       report.push({file,w,actual:box.w,fontsize:box.fontsize});
     }
     console.log('Checked',++total,file);
   }
   await p.close();
 }
 await Promise.all([run(),run(),run()]);
 for(const [file,url] of links){
   const [target,id]=url.split('#'),to=target.split('?')[0]||file;
   if(!ids[to]||(id&&!ids[to].has(decodeURIComponent(id))))errors.push([file,'broken',url]);
 }
 fs.writeFileSync(path.join(dest,'initial.json'),JSON.stringify({errors,smalls}));
 const p=await browser.newPage({viewport:{width:375,height:750}});p.setDefaultTimeout(6000);
 p.on('pageerror',e=>errors.push(String(e)));
 await p.goto(root+'index.html?view=compact');
 check(await p.locator('.reader').evaluate(x=>getComputedStyle(x).fontSize==='10.8px'),'force compact');
 await p.locator('.choices a[href*="np.html"]').click();await idle(p);
 check(p.url().endsWith('/np.html?view=compact'),'NP compact navigation');
 check(await p.locator('.reader').evaluate(x=>getComputedStyle(x).fontSize==='10.8px'),'NP compact font');
 await p.locator('main a[href="#s3"]').first().click();await idle(p);
 check(p.url().endsWith('/np.html?view=compact#s3'),'NP compact section');
 await p.locator('#s3 a[href*="index.html"]').filter({hasText:'总目录'}).first().click();await idle(p);
 check(p.url().endsWith('/index.html?view=compact'),'NP compact home');
 await p.locator('.choices a[href*="topics.html"]').click();
 await p.waitForLoadState();
 check(p.url().includes('topics.html?view=compact'),'compact navigation');
 for(const [q,expect] of [['并查集','lecture-21'],['KMP','lecture-19'],['L16','lecture-16'],['L19.04','lecture-19.html?view=compact#t4'],['A3 Q2','exercises.html?view=compact#a3-q2'],['Chernoff','lecture-16'],['NP 速查','/np.html?view=compact'],['不存在zz991','']]){
    await p.locator('#filter').fill(q);
    const hrefs=await p.locator('.topic:not([hidden])').evaluateAll(links=>links.map(l=>l.href));
    check(expect?hrefs.some(h=>h.includes(expect)):!hrefs.length,[q,expect,hrefs.slice(0,3)]);
 }
 await p.locator('#clear').click();
 await p.locator('#type').selectOption({label:'定义'});
 check(await p.locator('.topic:not([hidden])').count()>10,'type filter');
 await p.locator('#clear').click();
 await p.locator('#filter').fill("L19.04");
 await p.locator('.topic:not([hidden])').first().click();await idle(p);
 check(p.url().endsWith('?view=compact#t4'),'compact target');
 await p.locator('#t4 .up a').first().click();check(p.url().endsWith('?view=compact#top'),'compact return');
 await p.goto(root+'exercises.html?view=compact');
 await p.locator(".picker").selectOption("l25-q3");await idle(p);
 check(p.url().endsWith('?view=compact#l25-q3'),'jump to question');
 check((await p.locator('#l25-q3').boundingBox()).y<80,'anchor position');
 await p.goto(root+'exercises.html');
 await p.locator('.quick input').fill("L17 Q3");await p.locator('.quick button').click();await idle(p);
 check(p.url().endsWith('#l17-exercise-3'),'desktop quick jump');
 await browser.close();
 const summary={root,links:links.length,checked:report.length,errors,smalls,report};
 fs.writeFileSync(path.join(dest,'results.json'),JSON.stringify(summary,null,2));
 console.log('links',links.length,'tests',report.length,'errors',errors.length,'small math',smalls.length,JSON.stringify(errors.slice(0,10)));
 if(errors.length)process.exitCode=1;
})().catch(err=>{console.error(err);process.exit(1)});

