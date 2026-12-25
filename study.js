// Recommendation order is independent of the legacy tree and four-week mock pool.
const stages = ["Arrays & Hashing", "Two Pointers, Sliding Window & Binary Search", "Linked Lists, Stacks & Queues",
  "Trees, BSTs & Tries", "Backtracking", "Graphs & Graph Traversal",
  "Heaps, Intervals & Greedy Algorithms", "Dynamic Programming"];

// The topic checks have no effect on the judge or the learner's record.
const topicChecks = [
  {
    name:"Hash set", guide:"bronze/intro-sets",
    question:"Insert these numbers into a set. How many distinct values remain?",
    options:["2","3","4"], answer:1, clue:"Look for a value that appears twice.",
    why:"The second 4 is already in the set. Only 4, 7 and 2 remain.",
    alt:"Four array entries in order: 4, 7, 4, 2.",
    glyph:'<rect x="2" y="7" width="20" height="10" rx="2"/><path d="M9 7v10m6-10v10"/>',
    draw: solved => topicCells([4,7,4,2], solved?[0,1,3]:[], solved?["✓","✓","×","✓"]:["0","1","2","3"])
  },
  {
    name:"Binary search", guide:"silver/binary-search-sorted-array",
    question:"Find 8. The middle value is 6. Which part should you search next?",
    options:["2, 4","6, 8, 9","8, 9"], answer:2, clue:"Can the middle value still be the answer?",
    why:"8 is greater than 6. Discard the middle and every value to its left.",
    alt:"Sorted array 2, 4, 6, 8, 9. Middle is 6.",
    glyph:'<circle cx="10" cy="10" r="6"/><path d="m15 15 6 6M7 10h6"/>',
    draw: solved => topicCells([2,4,6,8,9],solved?[3,4]:[2],solved?["","","","L","R"]:["L","","mid","","R"])
  },
  {
    name:"Stack", guide:"gold/stacks",
    question:"Push 2, then 9, then 5. What does the first pop return?",
    options:["5","9","2"], answer:0, clue:"The newest value sits on top.",
    why:"5 was pushed last. Popping it makes 9 the new top.",
    alt:"The stack holds 2 at the bottom, 9 in the middle and 5 on top.",
    glyph:'<path d="M3 7l9-4 9 4-9 4zM3 12l9 4 9-4M3 17l9 4 9-4"/>',
    draw: solved => [2,9,5].map((v,i)=>{
      const x = solved && i===2?172:83, y=80-28*i;
      return tile(x,y,v,i===(solved?1:2),64,24);
    }).join("") + label(24,solved?52:24,"top") + line(40,solved?52:24,50,solved?52:24)
      + (solved?line(120,24,137,24)+label(172,51,"out"):"")
  },
  {
    name:"Tree height", guide:"silver/intro-tree",
    question:"Count nodes on the longest root-to-leaf path. What height does A return?",
    options:["2","3","4"], answer:1, clue:"Follow A through C to the deepest leaf.",
    why:"A → C → D contains three nodes. B belongs to a shorter branch.",
    alt:"Root A has children B and C. C has one child D.",
    glyph:'<path d="m10 8-5 8m9-8 5 8"/><circle cx="12" cy="5" r="3"/><circle cx="5" cy="19" r="3"/><circle cx="19" cy="19" r="3"/>',
    draw: solved => network([[110,16,"A"],[63,55,"B"],[157,55,"C"],[190,90,"D"]],[[0,1],[0,2],[2,3]],solved?[0,2,3]:[0])
  },
  {
    name:"Backtracking", guide:"bronze/complete-rec",
    question:"Your path is [3, 5]. Undo the last choice before trying 8. What stays?",
    options:["[5]","[ ]","[3]"], answer:2, clue:"Remove only the most recent choice.",
    why:"Pop 5. Keeping 3 lets you explore the sibling branch [3, 8].",
    alt:"The empty path leads to [3], then branches to [3, 5] and [3, 8].",
    glyph:'<path d="M6 4v11a4 4 0 0 0 4 4h9m-4-4 4 4-4 3M6 7h9m-3-3 3 3-3 3"/>',
    draw: solved => line(110,19,110,46)+line(110,46,58,86)+line(110,46,162,86)
      +tile(110,16,"[ ]",false,52,24)+tile(110,48,"[3]",solved,52,24)
      +tile(58,86,"[3, 5]",!solved,74,26)+tile(162,86,"[3, 8]",false,74,26)
  },
  {
    name:"Breadth-first search", guide:"gold/unweighted-shortest-paths",
    question:"BFS starts at A. Which nodes are exactly one edge away?",
    options:["B, C","B, D","C, D"], answer:0, clue:"Trace only edges touching A.",
    why:"B and C share an edge with A. D is two edges away.",
    alt:"Undirected edges A to B, A to C, B to D and C to D.",
    glyph:'<path d="m6 10 5-5m3 1 5 5m-1 4-5 4m-4-1-4-4m3-2h8"/><circle cx="5" cy="12" r="3"/><circle cx="13" cy="4" r="2"/><circle cx="19" cy="13" r="3"/><circle cx="11" cy="20" r="2"/>',
    draw: solved => network([[36,53,"A"],[110,18,"B"],[110,88,"C"],[184,53,"D"]],[[0,1],[0,2],[1,3],[2,3]],solved?[1,2]:[0])
  },
  {
    name:"Min-heap", guide:"silver/priority-queues",
    question:"Remove the minimum from this heap. Which value becomes the new root?",
    options:["9","7","4"], answer:2, clue:"The root must be no larger than either child.",
    why:"Removing 2 leaves 4 as the smallest value. It rises above 7 and 9.",
    alt:"Heap root 2 with children 4 and 7. Node 4 has child 9.",
    glyph:'<path d="M12 4 3 19h18zM7 13h10M12 13v6"/>',
    draw: solved => solved?network([[110,25,4],[60,78,9],[160,78,7]],[[0,1],[0,2]],[0]):
      network([[110,16,2],[65,54,4],[155,54,7],[34,90,9]],[[0,1],[0,2],[1,3]],[0])
  },
  {
    name:"Counting paths", guide:"gold/intro-dp",
    question:"You can climb 1 or 2 steps at a time. How many routes reach step 4?",
    options:["4","5","6"], answer:1, clue:"Your final move must start at step 2 or step 3.",
    why:"Two routes reach step 2 and three reach step 3. Together they give five.",
    alt:"Step numbers 0 through 4. Known route counts are 1, 1, 2, 3 and unknown.",
    glyph:'<path d="M3 20h18V4h-6v5H9v5H3zM9 14v6m6-11v11"/>',
    draw: solved => topicCells([1,1,2,3,solved?5:"?"],solved?[4]:[2,3],["0","1","2","3","4"])
  }
];

function label(x,y,value) {
  return `<text x="${x}" y="${y}" dy=".35em" text-anchor="middle">${value}</text>`;
}
function line(x,y,x2,y2) {
  return `<line x1="${x}" y1="${y}" x2="${x2}" y2="${y2}" stroke="var(--muted)" stroke-width="1.6"/>`;
}
function tile(x,y,value,active,w=36,h=36) {
  return `<g class="piece ${active?"lit":""}"><rect x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}" rx="7"/>${label(x,y,value)}</g>`;
}
function topicCells(values,active,indices) {
  return values.map((v,i)=>{
    const x = 110 + (i-(values.length-1)/2)*42;
    return tile(x,44,v,active.includes(i)) + label(x,79,indices[i]);
  }).join("");
}
function network(nodes,edges,active) {
  return edges.map(([i,j])=>line(nodes[i][0],nodes[i][1],nodes[j][0],nodes[j][1])).join("")
    + nodes.map(([x,y,v],i)=>`<g class="piece ${active.includes(i)?"lit":""}"><circle cx="${x}" cy="${y}" r="14"/>${label(x,y,v)}</g>`).join("");
}

function stageHeader(i,title,group) {
  const done = solvedOf(group), total = group.length;
  const glyph = topicChecks[i]?.glyph || '<path d="M3 19 10 6l4 7 3-4 5 10H3zM10 6V2h6l-2 2 2 2z"/>';
  return `<summary><span class="topic-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${glyph}</svg></span>
    <span class="topic-title"><span class="topic-index">0${i+1}</span>${title}</span>
    <span class="quiet">${total ? `${done===total?"✓ ":""}${done} / ${total}<span class="topic-meter" aria-hidden="true">${group.map(p=>`<i class="${p.status==="solved"?"filled":""}"></i>`).join("")}</span>`:"45 min"}</span></summary>`;
}

function quickCheck(i) {
  const q = topicChecks[i];
  return `<div class="quick-check" data-check="${i}">
    <svg viewBox="0 0 220 106" role="img" aria-label="${esc(q.alt)}">${q.draw(false)}</svg>
    <div class="challenge"><div class="quiz-title">Quick check · ${q.name}</div>
      <div role="status">${q.question}</div>
      <div class="choices">${q.options.map((opt,k)=>`<button type="button" data-choice="${k}">${opt}</button>`).join("")}
      <button type="button" data-choice="reset" hidden>Try again</button>
      <a href="https://usaco.guide/${q.guide}" target="_blank" rel="noopener">USACO Guide ↗</a></div>
    </div></div>`;
}

function answerCheck(button) {
  const box = button.closest(".quick-check"), q = topicChecks[box.dataset.check];
  const status = box.querySelector('[role="status"]'), choice = button.dataset.choice;
  const reset = choice === "reset", solved = Number(choice)===q.answer;
  if (!solved && !reset) {
    button.classList.add("miss");
    status.textContent = q.question+" "+q.clue;
    return;
  }
  const diagram = box.querySelector("svg");
  diagram.innerHTML = q.draw(solved);
  diagram.setAttribute("aria-label",solved?q.why:q.alt);
  status.textContent = solved ? "Correct! "+q.why : q.question;
  box.querySelectorAll("button").forEach(b=>{
    b.hidden = (b.dataset.choice==="reset") !== solved;
    b.classList.remove("miss");
  });
  box.querySelector("button:not([hidden])").focus({preventScroll:true});
}
const coreOf = list => list.filter(p => p.priority === "Core").sort((a,b) => a.rank-b.rank);
const byId = id => state.list.find(p => p.id === id);
const reviewDays = () => (store.get("reviewDays") || "1,3,7").split(",").map(Number);
const skipped = p => p.practice.skipped;
const missed = p => p.practice.misses > 0;
const reviewQueue = list => list.filter(p => isDue(p) || p.practice.flagged || missed(p) || p.status === "attempted")
  .sort((a,b) => Number(isDue(b))-Number(isDue(a)) || (a.due || "z").localeCompare(b.due || "z") || a.rank-b.rank);
function retryReason(p) {
  if (missed(p)) return "Your last submission didn't pass. Try a small case first.";
  if (p.practice.flagged) return "You flagged this for another attempt.";
  if (p.lastSolve?.hint) return "You used a hint last time. Try it from scratch today.";
  if (isDue(p)) return "Your scheduled review is due. Rebuild the idea from memory.";
  return "You attempted this problem. Try a fresh approach.";
}

function chooseTask(list, draftId, lastWasReview, preferredStage) {
  const core = coreOf(list), available = core.filter(p => p.status !== "solved" && !skipped(p));
  const resume = list.find(p => p.id === draftId && !skipped(p));
  if (resume) return {p:resume, action:"Resume", reason:"Pick up your unfinished attempt. " + resume.reason};
  const due = reviewQueue(list).find(p => isDue(p) && !skipped(p));
  if (due && (!lastWasReview || !available.length)) return {p:due, action:"Retry", reason:retryReason(due)};
  const weak = new Set(list.filter(p => missed(p) || p.lastSolve?.hint && isDue(p)).map(p => p.pattern));
  let p = available.find(p => p.stage === preferredStage) ||
          available.find(p => weak.has(p.pattern)) || available[0];
  if (!p) return {complete:core.every(x => x.status === "solved")};
  const goal = p;
  while (true) {
    const prior = available.find(x => p.requires.includes(x.id));
    if (!prior) break;
    p = prior;
  }
  const reason = goal !== p ? "Before " + goal.title + " — " + p.reason : p.reason;
  return {p, action:p.status === "attempted" ? "Resume" : "Start", reason};
}

function taskRow(p, active=false) {
  const done = p.status === "solved";
  return `<div class="study-row ${done?"done":active?"current":""}">
    ${icon(done?"check":"circle")}<a class="label" data-open="${p.id}" href="#/p/${p.id}">${esc(p.title)}</a>
    ${skipped(p)?`<button class="link" data-restore="${p.id}">Restore</button>`:""}</div>`;
}

// The map and list share the same details nodes so switching views preserves quick checks.
const mapObserver = new ResizeObserver(() => drawRoute());

function initTopicMap(core, current) {
  mapObserver.disconnect();
  const host = $("#stages");
  const titles = [...stages, "Mixed DSA Interviews"];
  const finals = solvedOf(core) === core.length;
  host.insertAdjacentHTML("afterbegin", '<svg class="trail" aria-hidden="true"></svg>');
  host.querySelectorAll(".stage").forEach((panel,i) => {
    const n = i+1, group = core.filter(p=>p.stage===n);
    const done = group.length > 0 && solvedOf(group) === group.length;
    const active = n === current || (finals && n===9);
    const count = group.length ? solvedOf(group)+" / "+group.length : "45 min";
    const glyph = panel.querySelector(".topic-mark").outerHTML;
    panel.id = "topic-panel-"+n;
    panel.insertAdjacentHTML("beforebegin", `<button type="button" class="map-stop" data-topic="${n}"
      aria-expanded="false" aria-controls="${panel.id}" aria-label="${n}. ${titles[i]}, ${count}${done?", completed":""}"
      ${active?'data-active aria-current="step"':""} ${done?"data-done":""}>
      <span class="map-medal">${glyph}<span class="map-no">${done?"✓":n}</span></span>
      <span class="map-caption">${titles[i]}<small>${active?"<strong>You’re here</strong> · ":""}${count}</small></span>
    </button>`);
  });
  showTopics(store.get("topicView")==="list"?"list":"map");
  mapObserver.observe(host);
}

function showTopics(view) {
  const host = $("#stages");
  const map = view==="map";
  host.classList.toggle("mapbox",map);
  document.querySelectorAll("[data-topic-view]").forEach(b=>{
    b.setAttribute("aria-pressed",String(b.dataset.topicView===view));
  });
  host.querySelectorAll(".stage").forEach(panel=>{
    const selected = +panel.dataset.stage===state.selectedTopic;
    panel.hidden = map && !selected;
    if (selected) panel.open = true;
    panel.previousElementSibling.setAttribute("aria-expanded",String(map && selected));
  });
  if (map) drawRoute();
}

function selectTopic(button) {
  const panel = button.nextElementSibling;
  const closing = !panel.hidden;
  state.selectedTopic = closing ? null : +button.dataset.topic;
  showTopics("map");
  if (closing) {
    button.focus({preventScroll:true});
    button.scrollIntoView({block:"nearest"});
  } else {
    const header = panel.querySelector("summary");
    header.focus({preventScroll:true});
    const compact = $("#stages").clientWidth < 660;
    (compact?button:panel).scrollIntoView({block:compact?"start":"nearest",behavior:reduced()?"instant":"smooth"});
  }
}

// Measure the actual badges so zoom, wrapping and open mobile panels keep their edges aligned.
function drawRoute() {
  const host = $("#stages.mapbox");
  if (!host?.clientWidth) return;
  const svg = host.querySelector(".trail");
  const origin = svg.getBoundingClientRect();
  const compact = host.clientWidth < 660;
  const points = [...host.querySelectorAll(".map-medal")].map(el=>{
    const r = el.getBoundingClientRect();
    return {x:r.left+r.width/2-origin.left,y:r.top+r.height/2-origin.top,done:el.parentElement.hasAttribute("data-done")};
  });
  svg.innerHTML = points.slice(1).map(({x,y},i)=>{
    const {x:a,y:b,done} = points[i];
    const turn = !compact && (i===2 || i===5);
    const bend = (i===2?1:-1)*host.clientWidth*.18;
    let path = `M ${a} ${b} `;
    if (compact) path += `C ${a} ${b+50} ${x} ${y-50} ${x} ${y}`;
    else if (turn) path += `C ${a+bend} ${b} ${x+bend} ${y} ${x} ${y}`;
    else path += `L ${x} ${y}`;
    const angle = compact || turn ? 90 : x>a ? 0 : 180;
    const cx = (x+a)/2 + (turn ? .75*bend : 0);
    return `<path class="route-line${done?" travelled":""}" d="${path}"/>
      <path class="route-arrow" d="M-4 -5L2 0L-4 5" transform="translate(${cx},${(b+y)/2}) rotate(${angle})"/>`;
  }).join("");
}

function bindMap() {
  const parent = $("#focusPage");
  parent.addEventListener("click",e=>{
    const toggle = e.target.closest("[data-topic-view]");
    if (toggle) {
      store.set("topicView", toggle.dataset.topicView);
      showTopics(toggle.dataset.topicView);
      return;
    }
    const node = e.target.closest(".map-stop");
    if (node) return selectTopic(node);
    const header = e.target.closest(".mapbox > .stage > summary");
    if (header) {
      e.preventDefault();
      selectTopic(header.parentElement.previousElementSibling);
    }
  });
  parent.addEventListener("keydown",e=>{
    if (e.key==="Escape" && e.target.closest(".mapbox") && state.selectedTopic) {
      selectTopic(parent.querySelector('.map-stop[aria-expanded="true"]'));
    }
  });
}

function renderStudy() {
  const list = state.list, core = coreOf(list), count = solvedOf(core);
  const queue = reviewQueue(list);
  $("#reviewCount").textContent = queue.length ? "(" + queue.length + ")" : "";
  const draft = store.get("activeDraft");
  const last = byId(store.get("last"));
  const resumeId = draft || (last?.status === "attempted" && store.get("draft:"+last.id) ? last.id : "");
  const pick = chooseTask(list, resumeId, store.get("lastReview")==="yes", Number(store.get("placement")));
  const p = pick.p, current = (p?.priority==="Core" && p.status!=="solved" ? p.stage : null) ||
    core.find(x => x.status !== "solved" && !skipped(x))?.stage;
  const prev = [...document.querySelectorAll("#stages > details[open]")].map(d => +d.dataset.stage);
  const expanded = prev.length && state.currentStage === current ? prev : [current];
  state.currentStage = current;
  const level = {Easy:0,Medium:1,Hard:2};
  const bridge = p?.practice.misses >= 2 && list.find(x => x.stage === p.stage && x.id !== p.id &&
    x.status !== "solved" && !skipped(x) && level[x.difficulty] < level[p.difficulty] &&
    (p.requires.includes(x.id) || x.pattern === p.pattern || x.module === p.module));
  const deferred = list.filter(skipped);
  $("#focusPage").innerHTML = `
    <div class="study-line"><h1 class="page-title">Roadmap</h1><span class="quiet">${count} / ${core.length} Core solved</span></div>
    <div class="progress-track"><i style="width:${100*count/core.length}%"></i></div>
    <section class="next-task">${p ? `
      <small>${pick.action==="Retry"?"Review":pick.action==="Resume"?"Continue":"Next up"} &nbsp; / &nbsp; ${esc(p.pattern)}</small>
      <h2>${esc(p.title)}</h2><p>${esc(pick.reason)}</p>
      <div class="study-actions"><a class="btn primary" data-open="${p.id}" data-action="${pick.action}" href="#/p/${p.id}">${pick.action} ${icon("arrow")}</a>
      <button class="btn ghost" data-skip="${p.id}">Skip for now</button></div>
      ${bridge?`<div class="extra">Try an easier step first · <a href="#/p/${bridge.id}">${esc(bridge.title)}</a></div>`:""}`
      : pick.complete ? '<h2>Core complete</h2><p>Try a timed problem with its topic hidden.</p><button class="btn primary" data-mixed>Start mixed practice</button>'
      : '<h2>Remaining tasks are skipped</h2><p>Restore a task to put it back in your path.</p><button class="btn primary" data-restore="'+core.find(x=>skipped(x)&&x.status!=="solved").id+'">Restore next Core task</button>'}
      ${!list.some(x => x.status) && !draft ? `<details class="extra"><summary>Already familiar with some topics?</summary>
        <p>Pick a stage and try its first exercise without a hint. Change your starting point anytime. Earlier tasks stay unsolved.</p>
        <select id="placement" aria-label="Starting stage">${stages.map((s,i)=>`<option value="${i+1}" ${Number(store.get("placement"))===i+1?"selected":""}>${esc(s)}</option>`).join("")}</select></details>`:""}
      ${store.get("placement")?`<button class="link" data-normal>Return to stage order</button>`:""}
    </section>
    <div class="study-line"><h3>DSA topics</h3>
      <div class="map-toggle" role="group" aria-label="Topic view">
        <button type="button" data-topic-view="map">Map</button>
        <button type="button" data-topic-view="list">List</button>
      </div>
    </div>
    ${!current && count<core.length && p?'<p>All unfinished Core problems are skipped. Restore one below to continue.</p>':""}
    <div id="stages">${stages.map((title,i)=>{
      const group = core.filter(x => x.stage===i+1);
      const todo = group.filter(x => x.status!=="solved" && !skipped(x));
      const first = [p,...todo].filter((x,k,a)=>x && todo.includes(x) && a.indexOf(x)===k).slice(0,3);
      const rest = group.filter(x=>!first.includes(x));
      const optional = list.filter(x=>x.stage===i+1 && x.priority==="Reinforcement");
      return `<details class="stage" data-stage="${i+1}" ${expanded.includes(i+1)?"open":""}>
        ${stageHeader(i,title,group)}
        ${quickCheck(i)}
        ${first.map(x=>taskRow(x,x===p)).join("")}
        ${rest.length?`<details><summary>All other Core tasks (${rest.length})</summary>${rest.map(x=>taskRow(x)).join("")}</details>`:""}
        ${optional.length?`<details><summary>Optional practice (${optional.length})</summary>${optional.map(x=>taskRow(x)).join("")}</details>`:""}
      </details>`;
    }).join("")}
    <details class="stage" data-stage="9">${stageHeader(8,"Mixed DSA Interviews",[])}
      <p>Practice an existing problem with the topic and hints hidden. Each problem counts only once.</p>
      <button class="btn" data-mixed>Start mixed practice</button></details></div>
    <a class="link" href="#/original">View original plan ↗</a>
    ${deferred.length?`<details class="extra"><summary>Skipped for now (${deferred.length})</summary>${deferred.map(x=>taskRow(x)).join("")}</details>`:""}`;
  initTopicMap(core,current);
  $("#reviewPage").innerHTML = `<h1 class="page-title">Review</h1><p>Due retries, flags and unfinished submissions.</p>
    <div class="review-list">${queue.length ? queue.map(x=>`<div class="study-row"><div class="label"><b>${esc(x.title)}</b>
      <span class="quiet">${isDue(x)?"Due · ":""}${esc(retryReason(x))}</span></div>
      ${x.practice.flagged?`<button class="link" data-unflag="${x.id}">Unflag</button>`:""}
      <a data-action="Retry" data-open="${x.id}" href="#/p/${x.id}" class="btn">Retry</a></div>`).join("") :
      '<p style="margin:18px 0">You’re caught up. Flag any problem to bring it here.</p>'}</div>
    <details class="extra"><summary>Review intervals · ${reviewDays().join(", ")} days</summary>
    <p>Use three increasing gaps for new schedules on this browser. Existing schedules keep their intervals.</p>
    <form class="study-actions" id="daysForm">${reviewDays().map((v,i)=>`<input type="number" required min="1" max="365" aria-label="Days before review ${i+1}" value="${v}">`).join("")}
    <button class="btn">Save</button></form></details>`;
}

async function preference(id, field, value) {
  const result = await api("/api/preference", {id,field,value});
  if (result.error) throw Error(result.error);
  byId(id).practice = result;
  renderStudy();
}

function startMixed() {
  const pool = state.list.filter(x => !skipped(x) && x.priority !== "Extra");
  const unseen = pool.filter(x => !x.status);
  const choices = unseen.length ? unseen : pool.length ? pool : state.list;
  const p = choices[Math.floor(Math.random()*choices.length)];
  state.mock = {id:p.id,started:false};
  startRetry(p.id);
  location.hash = "#/p/"+p.id;
}

function startRetry(id) {
  // Reopening a pending retry must preserve both the draft and its hint history.
  if (store.get("retry:"+id)==="yes") return;
  store.set("retry:"+id, "yes");
  store.set("attempt:"+id, null);
  store.set("assisted:"+id, null);
}

function bindStudy() {
  bindMap();
  $("#homeMain").addEventListener("click", async e => {
    const b = e.target.closest("button,a");
    if (!b) return;
    const d = b.dataset;
    if ("choice" in d) return answerCheck(b);
    if (d.skip || d.restore) {
      if (d.skip && store.get("activeDraft")===d.skip) store.set("activeDraft",null);
      await preference(d.skip || d.restore,"skipped",!!d.skip);
      $("#focusPage .primary")?.focus();
    }
    if (d.unflag) await preference(d.unflag,"flagged",false);
    if ("mixed" in d) startMixed();
    if ("normal" in d) { store.set("placement",null); renderStudy(); }
    if (d.open) {
      const review = b.closest("#reviewPage");
      const ids = (review ? reviewQueue(state.list) : coreOf(state.list)).map(x=>x.id);
      state.seq = {label:review?"Review":"Roadmap", back:review?"#/review":"#/roadmap", ids:ids.includes(d.open)?ids:[d.open]};
      store.set("seq",JSON.stringify(state.seq));
      if (d.action==="Retry") startRetry(d.open);
      const retry = d.action==="Retry" || (d.action==="Resume" && store.get("retry:"+d.open));
      store.set("lastReview",retry ? "yes":"no");
    }
  });
  $("#focusPage").onchange = e => {
    if (e.target.id==="placement") { store.set("placement",e.target.value); renderStudy(); }
  };
  $("#reviewPage").onsubmit = e => {
    e.preventDefault();
    const days = [...e.target.querySelectorAll("input")].map(x=>Number(x.value));
    if (days.some((v,i)=>i && v<=days[i-1])) return toast("Use increasing intervals.");
    store.set("reviewDays",days.join(","));
    renderStudy();
    toast("Review intervals saved");
  };
}

// Short traces remain hidden until the learner asks. Each step exposes only one decision.
const traces = {
  NCClimbingStairs: [
    ["Step", ["0","1","2","3","4"], ["1","1","2","?",""], [1,2], "You can move one or two steps. How many ways reach step 3?"],
    ["Step", ["0","1","2","3","4"], ["1","1","2","3","?"], [2,3], "What changes when the destination moves to step 4?"]
  ],
  NCHouseRobber: [
    ["Value", ["2","7","4","9"], ["2","7","?",""], [0,1], "Take 4 with the first house, or skip it. Which total wins?"],
    ["Value", ["2","7","4","9"], ["2","7","7","?"], [1,2], "Which earlier total may you combine with 9?"]
  ],
  NCLongestSubstringWithoutDuplicates: [
    ["Index", ["0 · a","1 · b","2 · c","3 · b"], ["L","","","R"], [0,1,2], "The set holds {a, b, c}. A second b arrives. Which characters must leave?"],
    ["Index", ["0 · a","1 · b","2 · c","3 · b"], ["","","L","R"], [2,3], "Now the set holds {c, b}. If a arrives, where will L move?"]
  ],
  NCDepthOfBinaryTree: [
    ["Call", ["root","left","right"], ["active","1","2"], [1,2], "The children returned their heights. What does the active call return?"],
    ["Call", ["root","left","right"], ["3","1","2"], [0], "The longer branch contributes two nodes. What should an empty call return?"]
  ],
  NCSubsets: [
    ["Input", ["3","5"], ["take","?"], [0], "Your path is [3]. What will the two choices for 5 produce?"],
    ["Input", ["3","5"], ["take","undo"], [1], "You recorded [3, 5]. What must the path contain before skipping 5?"]
  ]
};
function traceHTML(id, step=0) {
  const [name,labels,values,marked,prompt] = traces[id][step];
  const w = 270/labels.length;
  const boxes = labels.map((s,i)=>`<g transform="translate(${i*w+46},0)">
    <text x="${w/2}" y="16">${s}</text>
    <rect y="24" width="${w-3}" height="32" rx="6" fill="var(--${marked.includes(i)?"accent-soft":"surface-2"})"/>
    <text x="${w/2}" y="45" fill="var(--${marked.includes(i)?"accent":"text"})">${values[i]}</text></g>`).join("");
  return `<svg viewBox="0 0 320 62" role="img" aria-label="${name} ${labels.join(", ")}. Trace ${values.join(", ")}">
    <g text-anchor="middle" font-size="11" fill="currentColor"><text x="20" y="16">${name}</text>${boxes}</g></svg>
    <p>${prompt}</p><button class="btn" type="button" data-trace="${1-step}">${step?"Restart":"Show next step"}</button>`;
}

function attemptChanged() {
  const p = state.cur;
  if (!p || state.loadingCode) return;
  const code = editor.getValue();
  store.set((p.retry?"attempt:":"draft:")+p.id, code);
  if (code !== p.starter && code.trim()) store.set("activeDraft",p.id);
  else if (store.get("activeDraft")===p.id) store.set("activeDraft",null);
}

function bindAttempt(p) {
  const info = byId(p.id);
  const flag = $("#flag");
  const paint = () => {
    flag.textContent = info.practice.flagged ? "Unflag" : "Flag for review";
    flag.setAttribute("aria-pressed", String(!!info.practice.flagged));
  };
  paint();
  flag.onclick = async () => { await preference(p.id,"flagged",!info.practice.flagged); paint(); };
  $("#saveAttempt").onclick = async () => {
    const result = await api("/api/save",{id:p.id, retry:p.retry, code:editor.getValue()});
    if (result.saved) toast("Saved to data/" + result.saved);
  };
  $("#attemptMode").onclick = () => {
    if (p.retry) {
      store.set("retry:"+p.id,null);
      store.set("assisted:"+p.id,"yes");
    } else startRetry(p.id);
    if (store.get("activeDraft")===p.id) store.set("activeDraft",null);
    openProblem(p.id);
  };
  const trace = $("#desc .trace");
  if (trace) trace.onclick = e => {
    if (e.target.dataset.trace) trace.innerHTML = traceHTML(p.id, Number(e.target.dataset.trace));
  };
}

function fillFilters() {
  if ($("#pattern").options.length > 1) return;
  const patterns = [...new Set(state.list.map(x=>x.pattern))].sort();
  for (const text of patterns) $("#pattern").add(new Option(text,text));
  for (const key of ["priority","pattern","source","status"]) {
    const el = $("#"+key);
    el.value = ui[key] || "all";
    el.onchange = () => { ui[key]=el.value; renderList(); };
  }
}
