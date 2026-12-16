// Preserve native MathML for copying and assistive technology. Only equations
// wider than their column need a second, visually reflowed representation.
const reader = document.querySelector(".reader");
const equations = [...reader.querySelectorAll("math")];
const ns = "http://www.w3.org/1998/Math/MathML";
const wrapped = new Map();

function splitRow(nodes) {
  const groups = [];
  let group = [];
  let depth = 0;
  for (const node of nodes) {
    // A sign after a closing absolute-value bar can be emitted as an identifier.
    const op = node.localName === "mo" || (node.localName === "mi" && /^[+−]$/.test(node.textContent))
      ? node.textContent : "";
    const space = node.localName === "mspace";
    const boundary = depth === 0 && (space || /^(=|:=|≤|≥|≠|⇔|→|⊆|∈|\+|−)$/.test(op));
    // Permit a long polynomial or set definition to continue on the next line.
    const inner = depth === 1 && (op === "+" ||
      (space && group.length && group[group.length - 1].textContent === ":"));
    if ((boundary || inner) && group.length) {
      groups.push(group);
      group = [];
    }
    if (space && !group.length) continue;
    group.push(node);
    // Pandoc can attach a power or subscript directly to a closing fence.
    const base = ["msub", "msup", "msubsup"].includes(node.localName) ? node.firstElementChild : node;
    const fence = base.localName === "mo" ? base.textContent : "";
    if (["(", "[", "{"].includes(fence)) depth++;
    if ([")", "]", "}"].includes(fence)) depth = Math.max(0, depth - 1);
    if (op === "," && depth === 0) {
      groups.push(group);
      group = [];
    }
  }
  if (group.length) groups.push(group);
  return groups;
}

function wrap(math) {
  const display = math.getAttribute("display") === "block";
  const outer = document.createElement("span");
  outer.className = display ? "wrapped-display" : "wrapped-inline";
  const source = document.createElement("span");
  source.className = "math-source";
  math.replaceWith(outer);
  outer.append(source);
  source.append(math);
  const root = (math.querySelector("semantics")||math).firstElementChild;
  const rows = [root.localName === "mrow" ? [...root.children] : [root]];
  for (const row of rows) {
    const line = document.createElement("span");
    line.className = "math-line";
    line.setAttribute("aria-hidden", "true");
    for (const nodes of splitRow(row)) {
      const piece = document.createElementNS(ns, "math");
      if (display) piece.setAttribute("displaystyle", "true");
      const content = document.createElementNS(ns, "mrow");
      content.append(...nodes.map(node => node.cloneNode(true)));
      piece.append(content);
      if (line.childNodes.length) line.append(document.createElement("wbr"));
      line.append(piece);
    }
    outer.append(line);
  }
  wrapped.set(math, outer);
}

const tables=[...reader.querySelectorAll("table")];
function available(el){
 const parent=el.closest("li,td,th,p,blockquote,h3,h4,summary")||el.parentElement;
 const style=getComputedStyle(parent);
 return parent.clientWidth-parseFloat(style.paddingLeft)-parseFloat(style.paddingRight)-2;
}
function reflow(){
 for(const [math, outer] of wrapped) outer.replaceWith(math);
 wrapped.clear();
 const headers=[];
 for(const table of tables){
   table.querySelectorAll("strong.key").forEach(el=>el.remove());
   table.classList.remove("stacked");
   if(table.closest("details:not([open]),[hidden]")) continue;
   const th=[...table.querySelectorAll("thead th")];
   if(!th.length)continue;
   const cell=table.clientWidth/th.length;
   if((document.body.classList.contains('np') && table.clientWidth<480)
      || (cell<54 && [...table.querySelectorAll('td,th')].some(t=>t.textContent.trim().length>=6))
      || [...table.querySelectorAll("td math,th math")].some(x=>x.getBoundingClientRect().width>cell-6)){
      table.classList.add("stacked");
      table.querySelectorAll("tbody tr").forEach(tr=>[...tr.cells].forEach((td,i)=>{
        if(!th[i]||!th[i].textContent.trim())return;
        const key=document.createElement("strong");
        key.className="key";
        key.append(...[...th[i].childNodes].map(ch=>ch.cloneNode(true))," · ");
        td.prepend(key);
        headers.push(...key.querySelectorAll("math"));
      }));
   }
 }
 const visible=[...equations,...headers].filter(m=>m.isConnected&&!m.closest("details:not([open]),[hidden],table.stacked thead"));
 const wide=visible.filter(m=>Math.max(m.scrollWidth,m.getBoundingClientRect().width)>available(m));
 wide.forEach(wrap);
 // Split long groups again at token boundaries. Fractions, radicals and scripts stay intact.
 const remaining=[...reader.querySelectorAll(".math-line > math")].filter(m=>m.getBoundingClientRect().width>available(m));
 for (const piece of remaining){
   let row=piece.firstElementChild;
   while(row&&row.children.length===1&&row.firstElementChild.localName==="mrow")row=row.firstElementChild;
   if(!row||row.children.length<2)continue;
   const limit=available(piece)*.84;
   const groups=[];
   let g=[],width=0;
   for(const x of row.children){
      const w=x.getBoundingClientRect().width;
      if(g.length && width+w>limit){groups.push(g);g=[];width=0}
      g.push(x);width+=w+1;
   }
   groups.push(g);
   const items=[];
   for(const nodes of groups){
     const m=piece.cloneNode(false), r=document.createElementNS(ns,"mrow");
     r.append(...nodes);m.append(r);
     if(items.length)items.push(document.createElement("wbr"));
     items.push(m);
   }
   piece.replaceWith(...items);
 }
 const scales=[];
 for(const piece of reader.querySelectorAll(".math-line > math")){
   const w=piece.getBoundingClientRect().width;
   const avail=available(piece);
   if(w>avail&&avail>0)scales.push([piece,avail/w]);
 }
 for(const [m,s] of scales)m.style.fontSize=(s*.97)+'em';
}

let lastWidth = -1;
let request = 0;
function scheduleReflow() {
  if (request) return;
  request = requestAnimationFrame(() => {
    request = 0;
    reflow();
  });
}
function resize() {
  if (reader.clientWidth === lastWidth) return;
  lastWidth = reader.clientWidth;
  scheduleReflow();
}
if (window.ResizeObserver) new ResizeObserver(resize).observe(reader);
else window.addEventListener('resize', resize);
resize();
if (document.fonts) document.fonts.ready.then(scheduleReflow);

const answersButton = reader.querySelector('#toggle-answers');
if (answersButton) {
  const answers = [...reader.querySelectorAll('.answer')];
  answersButton.hidden = false;
  answersButton.addEventListener('click', () => {
    const hide = !answers[0].hidden;
    answers.forEach(el => el.hidden = hide);
    answersButton.textContent = hide ? '显示解答' : '隐藏解答';
    if (!hide) scheduleReflow();
  });
}

for (const toggle of reader.querySelectorAll('button.all')) {
  const proofs = [...toggle.closest('section').querySelectorAll('.proof')];
  const updateProofs = () => {
    toggle.textContent = (proofs.every(d=>d.open) ? '收起' : '展开') + toggle.dataset.caption;
  };
  proofs.forEach(el=>el.addEventListener('toggle',updateProofs));
  updateProofs();
  toggle.hidden = false;
  toggle.addEventListener('click',()=>{
    const show = !proofs.every(d=>d.open);
    proofs.forEach(d=>d.open=show);
    updateProofs();
  });
}
for(const el of reader.querySelectorAll('.proof,.hint')){
  el.addEventListener('toggle',()=>{
    if(el.open) scheduleReflow();
  });
}
const picker=reader.querySelector(".picker");
if(picker)picker.addEventListener("change",()=>{
 if(picker.value) location.hash=picker.value;
 picker.selectedIndex=0;
});
const form=reader.querySelector(".quick");
const normalize=s=>s.toLowerCase().normalize("NFKC").replace(/[\s._–—\-#()（）]/g,"");
if(form){
  form.hidden=false;
  const links=[...reader.querySelectorAll('.exjump a')];
  form.addEventListener("submit",ev=>{
    ev.preventDefault();
    const key=normalize(form.querySelector("input").value).replace("exercise","q");
    const item=links.find(a=>normalize(a.textContent).replace("exercise","q")===key)
      || links.find(a=>normalize(a.textContent)===key.replace(/^(\d+)q/,"l$1q"))
      || links.find(a=>normalize(a.textContent)==="q"+key.padStart(2,"0"));
    form.querySelector("output").textContent=item?"":"请核对题号";
    if (item && key) item.click();
  });
}
const search = reader.querySelector('#filter');
if(search){
 const type=reader.querySelector('#type'), hit=reader.querySelector('#hit');
 const sets=[...reader.querySelectorAll('.set')];
 const tabs=[...reader.querySelectorAll('.jump a')];
 const items=[...reader.querySelectorAll('.topic')];
 const corpus=items.map((a,i)=>normalize((window.corpus||[])[i]||a.textContent));
 search.parentElement.hidden=false;
 function filter(){
   const value=search.value.toLowerCase().normalize("NFKC").trim();
   const terms=value.split(/\s+/).map(normalize).filter(Boolean);
   const ref=value.match(/^(?:l(?:ecture)?\s*(\d+)|第\s*(\d+)\s*讲)(?:[.．\-](\d+))?$/);
   const specific=/^(a[1-4]|l\d+)\s*q\s*\d+$/i.test(value)||/^q\d+$/i.test(value);
   let n=0;
   items.forEach((a,i)=>{
     const tag=a.querySelector("span").textContent.toLowerCase().replace("exercise","q");
     let ok=terms.every(t=>corpus[i].includes(t));
     if(ref)ok=tag.startsWith("l"+Number(ref[1]||ref[2])+".")&&(!ref[3]||Number(tag.split(".")[1])===Number(ref[3]));
     if(specific)ok=normalize(tag)===normalize(value)||normalize(tag)===value.replace(/^q(\d)$/,'q0$1');
     a.hidden=!ok || !!(type.value&&!a.dataset.k.includes(type.value));
     if(!a.hidden)n++;
   });
   sets.forEach((s,i)=>{s.hidden=!s.querySelector('.topic:not([hidden])');tabs[i].hidden=s.hidden||!!value});
   reader.querySelector('.jump').hidden=!!value;
   hit.textContent=n?'找到 '+n+' 条'+(value?' · 含正文与推导':''):'没有匹配项，请试试其他编号或关键词。';
 }
 search.oninput=type.onchange=filter;
 reader.querySelector('#clear').onclick=()=>{search.value=type.value="";filter();search.focus()};
 window.addEventListener("pageshow",filter);
 filter();
}
const compact=new URLSearchParams(location.search).get("view")==="compact";
if(compact){
 for(const a of document.links){
   if(!a.getAttribute("href").startsWith("#")){
     const query=new URLSearchParams(a.search);
     query.set("view","compact");
     a.search=query.toString();
   }
 }
}
if(location.hash){
 const target=document.getElementById(decodeURIComponent(location.hash.slice(1)));
 if(target)window.addEventListener("load",()=>requestAnimationFrame(()=>target.scrollIntoView()),{once:true});
}
