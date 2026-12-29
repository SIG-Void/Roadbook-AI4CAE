// Each preview comes from the same public archive as its adjacent ZIP.
(() => {
  const browser = document.querySelector(".run-browser");
  if (!browser) return;
  const t = (cn,en) => document.body.dataset.locale === "zh" ? cn : en;
  const category = browser.querySelector("#run-group");
  const query=browser.querySelector('#run-query');
  const tasks=[...browser.querySelectorAll('.run-task')];
  const pages=browser.querySelector('.task-pages');
  const previous=pages.querySelector('[data-prev]');
  const next=pages.querySelector('[data-next]');
  const expand=pages.querySelector('[data-all]');
  const count=browser.querySelector('.task-count');
  const panelCache=new Map();
  const keywords=tasks.map(row=>[row.id,row.dataset.title,row.querySelector('.task-aim').textContent,
    row.querySelector('pre').textContent].join(' ').toLowerCase());
  const size=10;
  let offset=0, all=false, filtered=[];
  const selected = new URL(location.href).searchParams.get('benchmark');
  if ([...category.options].some(option => option.value === selected)) category.value = selected;
  function rememberGroup(){
    const url = new URL(location.href);
    for (const link of [url, alternatePage]) {
      if (category.value === 'all') link.searchParams.delete('benchmark');
      else link.searchParams.set('benchmark', category.value);
    }
    history.replaceState(history.state, '', url);
    updateAlternateLink();
  }
  function filter(){
    const term=query.value.trim().toLowerCase().replace(/^#/,'');
    const type=category.value;
    filtered=tasks.filter((row,index)=>{
      const atlas=row.id.startsWith('atlas-');
      return (type==='all'||type===row.dataset.group||(type==='atlas'&&atlas)||(type==='cad'&&!atlas))
        && keywords[index].includes(term);
    });
    offset=0;
    all=false;
  }
  function draw(){
    const total=filtered.length;
    const shown=new Set(all?filtered:filtered.slice(offset, offset+size));
    for(const task of tasks) task.hidden=!shown.has(task);
    pages.hidden=total<=size;
    previous.disabled=all||offset===0;
    next.disabled=all||offset+size>=total;
    expand.textContent=all?t('分页显示','Show pages'):t('显示全部 ','Show all ')+total+t(' 题',' tasks');
    count.textContent=total?(all||total<=size?total+t(' 道题',' tasks'):(offset+1)+'–'+(offset+shown.size)+' / '+total):t('没有匹配的题目','No matching tasks');
  }
  function restore(){
    const current=tasks.find(row=>row.id===location.hash.slice(1));
    if(!current)return;
    if(!filtered.includes(current)){
      query.value='';category.value='all';rememberGroup();filter();
    }
    if(!all) offset=Math.floor(filtered.indexOf(current)/size)*size;
    draw();
    current.open=true;
    current.scrollIntoView({block:'start',behavior:'instant'});
  }
  function filterChanged(){
    if(tasks.some(row=>'#'+row.id===location.hash))rememberView('questions');
    filter();draw();
  }
  function page(nextOffset,showAll=false){
    offset=nextOffset;all=showAll;draw();rememberView('questions');
    browser.scrollIntoView({block:'start',behavior:'instant'});
  }
  query.oninput=filterChanged;
  category.onchange=()=>{rememberGroup();filterChanged()};
  previous.onclick=()=>page(Math.max(0,offset-size));
  next.onclick=()=>page(offset+size);
  expand.onclick=()=>page(0,!all);
  browser.querySelector('.task-tools').hidden=false;
  filter();draw();restore();
  window.addEventListener('hashchange',restore);
  window.addEventListener('load',restore);
  browser.closest('article').addEventListener('click',event=>{
    const link=event.target.closest('a');
    if (link?.matches('.release a[href*="?benchmark="]') && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
      event.preventDefault();
      category.value = new URL(link.href).searchParams.get('benchmark');
      query.value = '';
      rememberGroup();
      filter();draw();
      rememberView('questions');
      document.getElementById('questions').scrollIntoView({block:'start',behavior:'instant'});
      return;
    }
    if(link && link.hash && link.hash===location.hash && tasks.some(t=>'#'+t.id===link.hash))restore();
  });
  const el = (tag,text,cls="")=>{
    const n=document.createElement(tag);
    if (cls) n.className=cls;
    if (text!=null) n.textContent=text;
    return n;
  };
  const fmt=n=>Number(n.toFixed(4)).toString();
  const statuses={completed:"已返回",failed:"工具报错",running:"当时仍在运行",slept:"等待结束",returned:"已返回",terminated:"已终止","no output":"无返回"};
  function showStep(s){
    const row=el("div",null,"trace-item");
    const o=s.observation;
    row.append(el("b","#"+s.step_id+" · "+s.tool_calls.map(c=>c.function_name).join(", ")));
    const exit=o.exit_codes ? t("退出码 ","exit ")+o.exit_codes.join(", ") : "";
    const status=t(statuses[o.status]||o.status,o.status==="running"?"running at capture":o.status);
    row.append(document.createTextNode("　"+[status,exit,o.wall_seconds!=null?o.wall_seconds+" s":""].filter(Boolean).join(" · ")));
    if(s.evidence) row.append(el("p",s.evidence,"trace-evidence"));
    const list=field=>[...new Set(s.tool_calls.flatMap(c=>c[field]||[]))];
    const files=list("files");
    const terms=[...new Set([...list("command_terms"), ...list("terms")])];
    if(terms.length)row.append(el("p",t("关键词　","Terms · ")+terms.join(", ")));
    if(files.length)row.append(el("p",t("涉及文件　","Files · ")+files.join(", ")));
    const values=[...(o.signals||[]),...(o.values||[]).map(v=>v.label+" = "+v.value),...(o.quantities||[]).map(v=>v.value+" "+v.unit)];
    if(values.length)row.append(el("p",t("反馈摘录　","Observed · ")+values.join(" · "),"trace-muted"));
    return row;
  }
  function reader(panel,data,close){
    const {score,steps}=data;
    const notes=steps.filter(s=>s.evidence);
    const tabs=el("div",null,"trace-tabs");
    const body=el("div");
    const buttons=[];
    function tab(label,view) {
      const button=el("button",label); button.type="button";
      button.onclick=()=>{
        buttons.forEach(b=>b.setAttribute("aria-pressed",String(b===button)));
        body.replaceChildren();
        view();
      };
      buttons.push(button); tabs.append(button);
    }
    function showScore(){
      if (score.criteria) {
        body.append(el("p",t("本轮得分 ","Round score ")+score.raw_score+" / "+score.maximum_score+" ≈ "+(100*score.reward).toFixed(1)+"%"));
        const missed=el("input");missed.type="checkbox";
        const filter=el("label",t(" 只看失分项"," Only lost points"));
        filter.prepend(missed);const rows=el("div");
        function draw(){
          const list=score.criteria.filter(c=>!missed.checked || (c.weight>0?!c.met:c.met));
          rows.replaceChildren(...list.map(c=>{
            const row=el("div",null,"trace-item");
            row.append(el("b","#"+c.item+"　"+c.points+" / "+c.weight),el("p",c.criterion));return row;
          }));
        }
        missed.onchange=draw;
        body.append(filter,el("p",t("前一项为实际分，后一项是该项权重。负权重命中时扣分。","Points awarded / criterion weight. A matched penalty subtracts points."),"trace-muted"),rows);draw();
      } else {
        const reviewed=score.official_score===null;
        body.append(el("p",(reviewed?t("复算分 ","Recomputed score "):t("官方分 ","Official score "))+fmt(score.official_score??score.recomputed_score)+"　"+t("诊断分 ","Diagnostic score ")+fmt(score.diagnostic_score)));
        if (reviewed) body.append(el("p",t("初评异常　","Original error · ")+(score.initial_error||score.failure_stage)));
        body.append(el("p",t("参考质量 ","Reference mass ")+fmt(score.reference_mass_g)+"\u00a0g　"+t("提交质量 ","Submitted mass ")+fmt(score.mass_g)+"\u00a0g"));
        body.append(el("p",t("违反约束 ","Violations ")+score.violations+" · "+t("工况 ","Load cases ")+score.load_cases+" · "+t("其中预留 ","held out ")+score.held_out_cases));
        for (const [name,value] of Object.entries(score.constraint_checks||{})){
          if (value < 1-1e-6) body.append(el("p",t("单项约束分　","Constraint score · ")+name+" "+fmt(value)+" / 1"));
        }
        const sf=Object.entries(score.load_case_safety_factors||{}).sort((a,b)=>a[1]-b[1]);
        if(sf.length)body.append(el("p",t("按安全系数从低到高排列。hv_ 表示预留工况。","Safety factors in ascending order. The hv_ prefix marks held-out cases."),"trace-muted"));
        for (const [label,num] of sf)body.append(el("div",fmt(num)+"　"+label,"trace-item"));
      }
    }
    function showTrace(){
      const input=el("input",null,"step-query");input.type="search";
      input.placeholder=t("查步骤号、文件名或命令词，如 68、ccx","Step ID, filename or term, e.g. 68 or ccx");
      input.setAttribute("aria-label",input.placeholder);
      const list=el("div"), nav=el("div",null,"step-pager");
      const prev=el("button",t("← 上一组","← Previous")), next=el("button",t("下一组 →","Next →")), count=el("span");
      nav.append(prev,count,next);
      let pos=0;
      const size=5;
      function draw(){
        const query=input.value.trim().toLowerCase();
        const results=!query?steps:steps.filter(s=>/^#?\d+$/.test(query)?s.step_id===Number(query.replace("#","")):JSON.stringify(s).toLowerCase().includes(query));
        list.replaceChildren(...results.slice(pos,pos+size).map(showStep));
        prev.disabled=pos===0;next.disabled=pos+size>=results.length;
        count.textContent=results.length ? (pos+1)+"–"+Math.min(results.length,pos+size)+" / "+results.length : t("未找到步骤","No matching step");
      }
      input.oninput=()=>{pos=0;draw()};
      prev.onclick=()=>{pos-=size;draw()};next.onclick=()=>{pos+=size;draw()};
      body.append(input,el("p",t("步骤沿用原编号。关键词和数值来自操作及反馈，可能包含中间结果。","Original step IDs. Terms and values can refer to intermediate results."),"trace-muted"),nav,list);draw();
    }
    if(notes.length)tab(t("关键步骤","Highlights"),()=>body.append(...notes.map(showStep)));
    tab(t("操作轨迹","Tool steps"),showTrace);
    tab(t("评分明细","Scores"),showScore);
    const done=el("button",t("收起","Close"));done.onclick=close;tabs.append(done);
    panel.replaceChildren(tabs,body);buttons[0].click();
  }
  browser.querySelectorAll(".trace-toggle").forEach(btn=>{
    btn.hidden=false;
    const entry=btn.closest(".run-entry");
    const panel=el("div",null,"trace-panel");panel.hidden=true;
    entry.append(panel);
    function toggle(){
      panel.hidden=!panel.hidden;
      btn.setAttribute("aria-expanded",String(!panel.hidden));
      btn.querySelector("span").textContent=panel.hidden?"＋":"−";
    }
    btn.onclick=async()=>{
      toggle(); if(panel.hidden||panel.dataset.loaded)return;
      const url=btn.dataset.preview;
      panel.textContent=t("正在读取…","Loading…");
      try{
        if(!panelCache.has(url)) panelCache.set(url,fetch(url).then(r=>{if(!r.ok)throw Error();return r.json()}));
        const data=await panelCache.get(url);
        reader(panel,data,()=>{toggle();btn.focus()});
        panel.dataset.loaded="true";
      }catch{
        panelCache.delete(url);
        panel.textContent=t("在线预览暂时无法读取。下载右侧 ZIP 可查看轨迹与评分。","Preview unavailable. The ZIP includes the tool trace and scores.");
      }
    };
  });
})();
