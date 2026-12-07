(function(){
  const $=s=>document.querySelector(s), $$=s=>document.querySelectorAll(s);
  const overlay=$('#results'), input=$('#q'), out=$('#out');
  let index=null, loading=false;
  async function ensure(){
    if(index||loading)return; loading=true;
    const r=await fetch('SEARCH_JSON'); index=await r.json(); loading=false;
  }
  function open(q){overlay.classList.add('on');input.focus();input.value=q||'';ensure().then(()=>run(input.value))}
  function close(){overlay.classList.remove('on')}
  function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
  function run(q){
    if(!index){out.innerHTML='<div class="hint">Loading index…</div>';return}
    q=q.trim().toLowerCase();
    if(!q){out.innerHTML='<div class="hint">Type a recipe, a resource, or a capability. Esc to close.</div>';return}
    const terms=q.split(/\s+/).slice(0,5), res=[];
    for(const e of index){
      let score=0; const hay=e[4];
      for(const t of terms){const i=hay.indexOf(t); if(i<0){score=-1;break} score+= i===0?6:(hay[i-1]===' '?4:2)}
      if(score>0)res.push([score,e]);
    }
    res.sort((a,b)=>b[0]-a[0]);
    out.innerHTML=res.slice(0,30).map(([s,e])=>
      `<a class="res" href="${e[1]}" target="_blank" rel="noopener"><b>${esc(e[0])}</b><span>${esc(e[2])} · ${esc(e[3])}</span></a>`
    ).join('')||'<div class="hint">No match. Try a broader term.</div>';
  }
  document.addEventListener('keydown',e=>{
    if(e.key==='/'&&document.activeElement.tagName!=='INPUT'){e.preventDefault();open('')}
    if(e.key==='Escape')close();
  });
  document.querySelectorAll('[data-search]').forEach(b=>b.addEventListener('click',()=>open('')));
  const hero=$('#hero-q');
  if(hero)hero.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();open(hero.value)}});
  overlay&&overlay.addEventListener('click',e=>{if(e.target===overlay)close()});
  input&&input.addEventListener('input',()=>run(input.value));
  const tf=$('#tfilter');
  if(tf){
    tf.addEventListener('input',()=>{
      const q=tf.value.trim().toLowerCase(); let n=0;
      $$('.trow').forEach(el=>{
        const hit=!q||el.dataset.text.includes(q);
        el.style.display=hit?'':'none'; if(hit)n++;
      });
      const c=$('#tshown'); if(c)c.textContent=n;
    });
  }
  document.querySelectorAll('[data-copy]').forEach(btn=>{
    btn.addEventListener('click',async()=>{
      const el=document.getElementById(btn.dataset.copy);
      if(!el)return;
      try{await navigator.clipboard.writeText(el.textContent);btn.textContent='Copied';setTimeout(()=>btn.textContent='Copy prompt',1500)}catch(e){}
    });
  });
})();
