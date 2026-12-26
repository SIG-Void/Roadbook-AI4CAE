/* Interactive examples. The reference values are read from the downloadable files at build time. */
(() => {
  const zh = document.body.dataset.locale === "zh";
  const data = root => JSON.parse(root.querySelector('script[type="application/json"]').textContent);
  const saved = new URL(location.href).searchParams;
  const store = (params, hash) => {
    const next = new URL(location.href);
    for (const [name,value] of Object.entries(params)) {
      next.searchParams.set(name, value);
      alternatePage.searchParams.set(name, value);
    }
    next.hash = hash;
    if (next.protocol === "file:") next.search = location.search;
    history.replaceState(history.state, "", next);
    updateAlternateLink();
  };

  const viewer = document.querySelector("#bar-view");
  if (viewer) {
    const nodes = data(viewer);
    const buttons = [...viewer.querySelectorAll("button[data-file]")];
    const points = [...viewer.querySelectorAll(".sample-point")];
    const select = viewer.querySelector("select");
    const source = viewer.querySelector("details");
    const raw = source.querySelector("pre");
    const files = [...raw.querySelectorAll("code")];
    function focusRecord(field = "") {
      if (!source.open) return;
      const marks = [...raw.querySelectorAll("code:not([hidden]) mark")];
      const mark = marks.find(el => el.dataset.array === field) || marks[0];
      if (!mark) return;
      raw.scrollTop = Math.max(0, mark.offsetTop - raw.clientHeight * .45);
      raw.scrollLeft = 0;
    }
    source.addEventListener("toggle", () => focusRecord());
    source.querySelectorAll("[data-array]").forEach(btn => {
      btn.addEventListener("click", () => focusRecord(btn.dataset.array));
    });
    function showSource(mode, item) {
      const file = files.find(f => f.dataset.source === mode);
      files.forEach(f => { f.hidden = f !== file; });
      source.querySelector(".raw-name").textContent = " · " + file.dataset.name;
      const lines = file.textContent.split("\n");
      const matches = new Map();
      if (mode === "dat" || mode === "inp") {
        const record = mode === "dat" ? item.dat : item.deck;
        matches.set(lines.findIndex(s => s.trim() === record), mode);
      } else {
        // The exported ASCII arrays use one tuple per line.
        lines.forEach((s, i) => {
          const array = s.match(/Name="(NodeID|Points|U)"/);
          if (array) matches.set(i + 1 + item[mode], array[1]);
        });
      }
      const contents = document.createDocumentFragment();
      lines.forEach((s, i) => {
        if (i) contents.append("\n");
        if (matches.has(i)) {
          const mark = document.createElement("mark");
          mark.dataset.array = matches.get(i);
          mark.textContent = s;
          contents.append(mark);
        } else contents.append(s);
      });
      file.replaceChildren(contents);
      focusRecord();
    }
    function show(mode, id, changed=true) {
      if (!buttons.some(btn => btn.dataset.file === mode)) mode = "vtu";
      let item = nodes.find(n => n.id === Number(id)) || nodes[10];
      const outside = mode === "vtp" && item.vtp === null;
      if (outside) item = nodes[10];
      viewer.dataset.view = mode;
      select.value = item.id;
      for (const btn of buttons) btn.setAttribute("aria-pressed", String(btn.dataset.file === mode));
      for (const p of points) {
        const n = nodes.find(node => node.id === Number(p.dataset.id));
        p.dataset.active = String(n.id === item.id);
        const excluded = mode === "vtp" && n.vtp === null;
        p.classList.toggle("excluded", excluded);
        select.options[n.vtu].disabled = excluded;
      }
      let status, line, hint;
      const vector = "(" + item.u.join(", ") + ") mm";
      if (mode === "inp") {
        status = (zh ? "原始坐标 " : "Position ") + "(" + item.xyz.join(", ") + ") mm";
        line = "*NODE,NSET=ALL\n" + item.deck;
        hint = zh ? "第一列是节点编号，后三列是 x、y、z 坐标。右端节点 9 到 12 各承受 1,750 N 的轴向拉力。"
                  : "The first entry is the node ID, followed by x, y and z. Nodes 9 through 12 each carry 1,750 N along x.";
      } else if (mode === "dat") {
        status = (zh ? "位移 " : "Displacement ") + vector;
        line = "displacements (vx,vy,vz)\n" + item.dat;
        hint = zh ? "这一行来自 CalculiX 的位移表。编号后依次是三个方向的位移，单位为 mm。"
                  : "The CalculiX displacement table gives the node ID and three displacement components in mm.";
      } else {
        status = (zh ? "位移 " : "Displacement ") + vector;
        const i = item[mode];
        line = "NodeID[" + i + "]   " + item.id + "\nPoints[" + i + "]   " + item.xyz.join("  ") +
               "\nU[" + i + "]        " + item.u.join("  ");
        hint = mode === "vtp"
          ? (zh ? "只导出受力端的四边形面。方括号里的序号从 0 重新排起，NodeID 保留原始节点编号。"
                : "This export contains only the loaded face. Local indices restart at zero. NodeID preserves the original node numbers.")
          : (zh ? "两个六面体共用中间的四个节点。方括号表示从 0 起算的局部序号，坐标和位移按相同顺序排列。"
                : "The two solids share four middle nodes. Coordinates and displacements use the same zero-based local index.");
      }
      viewer.querySelector("#bar-status").textContent = status;
      viewer.querySelector(".file-line code").textContent = line;
      if (outside) hint = zh ? "这个端面仅含节点 9 到 12，图中已选中节点 11。切回体网格可查看其余节点。"
                             : "This face contains nodes 9 through 12. Node 11 is now selected. Switch to the volume mesh for the other nodes.";
      viewer.querySelector(".sample-hint").textContent = hint;
      // Coordinates and the computed displacement use the same node ID.
      const vectorText = values => "(" + values.join(", ").replaceAll("-", "−") + ")";
      const position = values => vectorText(values.map((v, i) => v === 0 ? "0" : v.toFixed(i === 0 ? 2 : 3)));
      const u = item.u.map(Number);
      const point = {
        id: item.id,
        xyz: vectorText(item.xyz),
        u: position(u),
        moved: position(item.xyz.map((v, i) => v + u[i]))
      };
      document.querySelectorAll("#bar-position [data-point]").forEach(el => {
        el.textContent = point[el.dataset.point];
      });
      showSource(mode, item);
      if (changed) store({file:mode,node:item.id}, "node");
    }
    buttons.forEach(btn => btn.addEventListener("click", () => show(btn.dataset.file, select.value)));
    points.forEach(p => p.addEventListener("click", () => show(viewer.dataset.view, p.dataset.id)));
    select.addEventListener("change", () => show(viewer.dataset.view, select.value));
    show(saved.get("file"), saved.get("node"), false);
  }

  const lab = document.querySelector("#shortlist");
  if (!lab) return;
  const {runs, labels} = data(lab);
  const byMethod = {ref:runs};
  const winner = runs[0];
  const slider = lab.querySelector("#keep");
  const methods = ["knn", "krr"];
  const idList = group => group.map(r => r.run).join(" · ");
  const coefficient = x => x.toFixed(7);
  const percent = (x,y) => (100 * Math.abs(x-y) / y).toFixed(3)+"%";
  for (const key of methods) {
    byMethod[key] = [...runs].sort((a,b) => a[key] - b[key] || a.run - b.run);
    const track = lab.querySelector('[data-method="'+key+'"] .rank-track');
    for (const run of byMethod[key]) {
      const tick = document.createElement("i");
      if (run === winner) tick.className = "winner";
      track.append(tick);
    }
  }
  function budget(changed=true) {
    const n = Number(slider.value);
    lab.querySelector("#keep-count").textContent = n;
    lab.querySelectorAll("[data-keep]").forEach(btn => btn.setAttribute("aria-pressed", String(Number(btn.dataset.keep) === n)));
    const best = [];
    const recovered = [];
    for (const key of methods) {
      const chosen = byMethod[key].slice(0,n);
      const first = runs.find(run => chosen.includes(run));
      best.push(first);
      recovered.push(runs.slice(0, 5).filter(run => chosen.includes(run)).length);
      const rank = byMethod[key].indexOf(winner) + 1;
      const row = lab.querySelector('[data-method="'+key+'"]');
      row.querySelectorAll(".rank-track i").forEach((el,i) => el.classList.toggle("picked",i<n));
      const hit = row.querySelector(".method-title span");
      hit.classList.toggle("found", rank<=n);
      hit.textContent = zh ? winner.run + " 号预测排名第 " + rank + "，" + (rank <= n ? "入选" : "未入选")
                           : winner.run + " ranks " + rank + (rank <= n ? " · selected" : " · omitted");
      row.querySelector(".rank-detail").textContent = zh
        ? `入选方案中，${first.run} 号的仿真 Cd 最低，为 ${coefficient(first.ref)}。`
        : `Design ${first.run} has the lowest CFD Cd on this shortlist (${coefficient(first.ref)}).`;
      lab.querySelector('[data-picks="'+key+'"]').textContent = idList(chosen);
    }
    const gap = best[0].ref - best[1].ref;
    let summary;
    if (gap) {
      const lower = gap > 0 ? (zh ? "核岭回归" : "kernel ridge") : (zh ? "五近邻法" : "5-NN");
      const higher = gap > 0 ? (zh ? "五近邻法" : "5-NN") : (zh ? "核岭回归" : "kernel ridge");
      const delta = coefficient(Math.abs(gap));
      summary = zh ? `各选 ${n} 个方案时，${lower}入选方案的最低 Cd 比${higher}低 ${delta}。`
                   : `With ${n} per shortlist, the lowest CFD Cd for ${lower} is ${delta} below that for ${higher}.`;
    } else {
      summary = zh ? `两份名单各有 ${n} 个方案。仿真 Cd 最低的 5 个方案中，五近邻法选中 ${recovered[0]} 个，核岭回归选中 ${recovered[1]} 个。`
                   : `Of the five lowest-drag designs, 5-NN includes ${recovered[0]} and kernel ridge includes ${recovered[1]} in their shortlists of ${n}.`;
    }
    lab.querySelector("#budget-outcome").textContent = summary;

    if (changed) store({keep:n}, "budget");
  }
  slider.value = saved.get("keep") || "2";
  slider.addEventListener("input", () => budget(false));
  slider.addEventListener("change", () => budget());
  lab.querySelectorAll("[data-keep]").forEach(btn => btn.addEventListener("click", () => {
    slider.value = btn.dataset.keep;
    budget();
  }));
  budget(false);
  const panel = document.querySelector("#prediction");
  const select = panel.querySelector("select");
  function inspect(id, changed=true) {
    const row = runs.find(r => r.run === Number(id)) || winner;
    select.value = row.run;
    panel.querySelector("#run-rank").textContent = (zh ? "仿真排名 " : "CFD rank ") + (runs.indexOf(row)+1) + " / 50";
    for (const key of ["ref", ...methods]) {
      const cols = panel.querySelectorAll('[data-value="'+key+'"] span');
      cols[1].textContent = coefficient(row[key]);
      cols[2].textContent = key === "ref" ? "—" : percent(row[key],row.ref);
      cols[3].textContent = byMethod[key].indexOf(row)+1;
    }
    panel.querySelector("#neighbor-ids").textContent = (zh ? "最接近的五个训练样本为 " : "Nearest training designs: ") +
      row.neighbors.map(v => v[0]).join(zh ? "、" : ", ") + (zh ? "。五近邻法取它们的仿真阻力系数均值。" : ". Their mean drag coefficient gives the 5-NN prediction.");
    const features = panel.querySelector("#shape-inputs");
    features.replaceChildren();
    labels.forEach((name,i) => {
      const dt = document.createElement("dt"), dd = document.createElement("dd");
      dt.textContent = name; dd.textContent = row.values[i];
      features.append(dt,dd);
    });
    panel.querySelector("#neighbor-values").textContent = (zh ? "五个近邻的 Cd 分别为 " : "Neighbor Cd values: ") +
      row.neighbors.map(v=>coefficient(v[1])).join(zh ? "、" : ", ") + (zh ? "。" : ".");
    const calculation = {
      run: row.run,
      predicted: coefficient(row.krr),
      ref: coefficient(row.ref),
      delta: coefficient(Math.abs(row.krr - row.ref)),
      percent: percent(row.krr, row.ref)
    };
    document.querySelectorAll("#error-example [data-calc]").forEach(el => {
      el.textContent = calculation[el.dataset.calc];
    });

    if (changed) store({run:row.run}, "error");
  }
  select.addEventListener("change", () => inspect(select.value));
  inspect(saved.get("run"),false);
})();
