/* IELTS cho Mập — test player. Book data files call IELTS.addBook({...}). */
const IELTS = (() => {
  const books = [];
  const BOOK_GROUPS = [
    { key: "cam", label: "📚 Cambridge", ids: [13, 14, 15, 16, 17, 18, 19, 20, 21] },
    { key: "vol", label: "🗂️ VOL", ids: [201, 202, 203, 204, 205, 206, 207, 208, 209] },
    { key: "recent", label: "📝 Recent Tests", ids: [101, 102, 103, 104, 105] }
  ];
  const ALL_BOOKS = BOOK_GROUPS.flatMap(g => g.ids);
  // a test can carry a display name (e.g. "8/12") instead of its number
  const testName = (t) => t.name || `Test ${t.n}`;
  const testShort = (t) => t.name || `T${t.n}`;
  const bookShort = (id) => id >= 200 ? `VOL ${id - 200}` : id === 101 ? "Reading" : id === 102 ? "Writing" : id === 103 ? "📅 December Tests" : id === 104 ? "🦆 Duck Circle Listening" : id === 105 ? "🦆 Duck Circle Reading" : id > 100 ? "Recent Tests" : `Cam ${id}`;
  const bookFull = (id) => id >= 200 ? `VOL ${id - 200}` : id === 101 ? "Recent Reading Tests" : id === 102 ? "Recent Writing Tests" : id === 103 ? "December Tests" : id === 104 ? "Duck Circle Listening" : id === 105 ? "Duck Circle Reading" : id > 100 ? "Recent Tests" : `Cambridge ${id}`;
  const SKILL_NAMES = { listening: "Listening", reading: "Reading", writing: "Writing", speaking: "Speaking" };

  // ---------- storage (never required to work) ----------
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
    del(k) { try { localStorage.removeItem(k); } catch {} }
  };
  // Tests moved to another book keep their saved progress: answers, scores, history, missions,
  // error log and "continue" link are re-keyed once. (Recent Reading 16-18 became Focus 1-3.)
  const MOVED_TESTS = [[101, 16, 103, 1], [101, 17, 103, 2], [101, 18, 103, 3]];
  (function migrateMovedTests() {
    const flag = "ielts:migrated:focus";
    if (store.get(flag, false)) return;
    try {
      for (const [ob, ot, nb, nt] of MOVED_TESTS) {
        const from = `${ob}:${ot}:`, to = `${nb}:${nt}:`;
        for (const k of Object.keys(localStorage)) {
          if (!k.startsWith(`ielts:${from}`)) continue;
          localStorage.setItem(`ielts:${to}` + k.slice(`ielts:${from}`.length), localStorage.getItem(k));
          localStorage.removeItem(k);
        }
        const hist = store.get("ielts:history", null);
        if (hist) {
          for (const e of hist) if (e.bookId === ob && e.test === ot) Object.assign(e, { bookId: nb, test: nt, bookTitle: "December Tests", id: e.id.replace(from, to) });
          store.set("ielts:history", hist);
        }
        const daily = store.get("ielts:daily", null);
        if (daily) {
          for (const d of Object.values(daily)) for (const list of [d.lParts, d.rPassages]) (list || []).forEach((x, i) => { if (x.startsWith(from)) list[i] = to + x.slice(from.length); });
          store.set("ielts:daily", daily);
        }
        const log = store.get("ielts:errlog", null);
        if (log) {
          for (const [id, e] of Object.entries(log)) {
            if (!id.startsWith(`${ob}-${ot}-`)) continue;
            const nid = `${nb}-${nt}-` + id.slice(`${ob}-${ot}-`.length);
            log[nid] = { ...e, id: nid, book: nb, test: nt };
            delete log[id];
          }
          store.set("ielts:errlog", log);
        }
        const last = store.get("ielts:last", null);
        if (last?.hash?.startsWith(`#/${ob}/${ot}/`)) store.set("ielts:last", { ...last, hash: `#/${nb}/${nt}/` + last.hash.slice(`#/${ob}/${ot}/`.length) });
      }
    } catch {}
    store.set(flag, true);
  })();
  const prefs = Object.assign({ theme: "default", font: "Lexend", size: 19 }, store.get("ielts:prefs", {}));
  function applyPrefs() {
    document.documentElement.dataset.theme = prefs.theme;
    document.documentElement.style.setProperty("--font", `"${prefs.font}", system-ui, sans-serif`);
    document.documentElement.style.setProperty("--size", prefs.size + "px");
    store.set("ielts:prefs", prefs);
  }

  // ---------- helpers ----------
  const h = (html) => { const t = document.createElement("template"); t.innerHTML = html.trim(); return t.content.firstElementChild; };
  const esc = (s) => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const LETTERS = "ABCDEFGHIJ";
  const fmt = (s) => { s = Math.max(0, Math.floor(s)); return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); };
  const icon = {
    back: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>',
    full: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>',
    play: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l14 8-14 8z"/></svg>',
    pause: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>',
    phones: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18v-6a9 9 0 0118 0v6"/><path d="M21 19a2 2 0 01-2 2h-1v-6h3zM3 19a2 2 0 002 2h1v-6H3z"/></svg>',
    mute: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5L6 9H2v6h4l5 4zM23 9l-6 6M17 9l6 6"/></svg>'
  };

  function norm(s) {
    // spaces are dropped so "87954 82361" == "8795482361"; currency signs are ignored
    return String(s ?? "").toLowerCase().replace(/[‘’`]/g, "'").replace(/[.,;:!?"£$€]/g, "").replace(/\s+/g, "");
  }
  function variants(ans) {
    const out = [];
    for (const alt of String(ans).split("|")) {
      let list = [alt];
      while (list.some(a => /\([^)]*\)/.test(a))) {
        list = list.flatMap(a => {
          const m = a.match(/\(([^)]*)\)/);
          return m ? [a.replace(m[0], m[1]), a.replace(m[0], "")] : [a];
        });
      }
      out.push(...list.map(norm));
    }
    return out;
  }
  const displayAns = (ans) => String(ans).split("|")[0];

  function bandFor(skill, score) {
    const L = [[39, 9], [37, 8.5], [35, 8], [32, 7.5], [30, 7], [26, 6.5], [23, 6], [18, 5.5], [16, 5], [13, 4.5], [10, 4], [8, 3.5], [6, 3], [4, 2.5], [0, 0]];
    const R = [[39, 9], [37, 8.5], [35, 8], [33, 7.5], [30, 7], [27, 6.5], [23, 6], [19, 5.5], [15, 5], [13, 4.5], [10, 4], [8, 3.5], [6, 3], [4, 2.5], [0, 0]];
    return (skill === "listening" ? L : R).find(([min]) => score >= min)[1];
  }

  // ---------- fireworks (canvas, ~4s) ----------
  function fireworks() {
    const cv = document.createElement("canvas");
    cv.className = "fireworks";
    document.body.append(cv);
    const ctx = cv.getContext("2d");
    const resize = () => { cv.width = innerWidth * devicePixelRatio; cv.height = innerHeight * devicePixelRatio; ctx.setTransform(devicePixelRatio, 0, 0, devicePixelRatio, 0, 0); };
    resize();
    const colors = ["#f0b429", "#d9413f", "#f9c6d3", "#4f95f0", "#1fc77e", "#ff8fab", "#ffffff"];
    const parts = [];
    const burst = () => {
      const x = innerWidth * (0.15 + Math.random() * 0.7), y = innerHeight * (0.15 + Math.random() * 0.4);
      const c = colors[Math.floor(Math.random() * colors.length)];
      for (let i = 0; i < 70; i++) {
        const a = Math.random() * Math.PI * 2, s = 2 + Math.random() * 5;
        parts.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s, life: 1, c: Math.random() < 0.25 ? "#fff" : c, r: 1.5 + Math.random() * 2 });
      }
    };
    let n = 0;
    const timer = setInterval(() => { burst(); if (++n >= 9) clearInterval(timer); }, 380);
    burst();
    const start = performance.now();
    (function frame(now) {
      ctx.clearRect(0, 0, innerWidth, innerHeight);
      for (const p of parts) {
        p.vx *= 0.985; p.vy = p.vy * 0.985 + 0.06; p.x += p.vx; p.y += p.vy; p.life -= 0.012;
        if (p.life <= 0) continue;
        ctx.globalAlpha = Math.max(0, p.life);
        ctx.fillStyle = p.c;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
      }
      if (now - start < 5200) requestAnimationFrame(frame); else cv.remove();
    })(start);
  }

  // ---------- error log (wrong answers + her explanations) ----------
  const ERROR_TYPES = ["Nghe nhầm / không nghe kịp", "Chính tả / số / ngữ pháp", "Không biết từ vựng", "Không nhận ra paraphrase", "Bị đánh lạc hướng (distractor)", "Đọc sai yêu cầu / giới hạn từ", "Hết giờ / đoán", "Khác"];
  const errlog = {
    get: () => store.get("ielts:errlog", {}),
    put(e) { const all = errlog.get(); all[e.id] = { ...(all[e.id] || {}), ...e, created: all[e.id]?.created || Date.now() }; store.set("ielts:errlog", all); },
    del(id) { const all = errlog.get(); delete all[id]; store.set("ielts:errlog", all); }
  };

  // ---------- word notes ----------
  // Double-click a word -> pink highlight + note box. Click a pink word -> view/edit its note.
  // Notes are stored by character offset inside the pane, so they re-apply after re-render.
  function textNodes(root) {
    const out = [], w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: n => n.parentElement.closest("select, textarea, .note-pop") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT
    });
    while (w.nextNode()) out.push(w.currentNode);
    return out;
  }
  function wrapAt(root, start, len, id) {
    let pos = 0;
    for (const n of textNodes(root)) {
      const L = n.data.length;
      if (start >= pos && start + len <= pos + L) {
        const r = document.createRange();
        r.setStart(n, start - pos); r.setEnd(n, start - pos + len);
        const m = document.createElement("mark");
        m.className = "note-mark"; m.dataset.note = id;
        r.surroundContents(m);
        return m;
      }
      pos += L;
    }
    return null;
  }
  function enableNotes(root, key) {
    let notes = store.get(key, []);
    const save = () => store.set(key, notes);
    for (const n of notes) wrapAt(root, n.start, n.len, n.id);

    root.addEventListener("dblclick", (e) => {
      if (e.target.closest("input, select, textarea, button, .note-mark")) return;
      const sel = window.getSelection();
      if (!sel.rangeCount) return;
      const r = sel.getRangeAt(0);
      const node = r.startContainer;
      if (node.nodeType !== 3 || node !== r.endContainer || !root.contains(node)) return;
      let a = r.startOffset, b = r.endOffset;
      while (b > a && /[\s.,;:!?"')\]]/.test(node.data[b - 1])) b--;   // trim trailing space/punctuation
      while (a < b && /[\s"'(\[]/.test(node.data[a])) a++;
      if (b <= a) return;
      let start = 0;
      for (const n of textNodes(root)) { if (n === node) break; start += n.data.length; }
      start += a;
      sel.removeAllRanges();
      const note = { id: "n" + Date.now(), start, len: b - a, text: "" };
      const m = wrapAt(root, start, note.len, note.id);
      if (!m) return;
      notes.push(note); save();
      openNote(m, note, true);
    });
    root.addEventListener("click", (e) => {
      const m = e.target.closest(".note-mark");
      if (!m) return;
      e.preventDefault(); e.stopPropagation();
      const note = notes.find(n => n.id === m.dataset.note);
      if (note) openNote(m, note, false);
    }, true);

    function openNote(m, note, isNew) {
      closeNotePop();
      const word = m.textContent;
      const pop = h(`<div class="note-pop"><div class="note-word">${esc(word)}</div>
        <textarea placeholder="Ghi chú cho từ này…"></textarea>
        <div class="note-btns"><button data-a="del">Xoá</button><button data-a="ok" class="primary">Lưu</button></div></div>`);
      const ta = pop.querySelector("textarea");
      ta.value = note.text;
      ta.oninput = () => { note.text = ta.value; save(); };
      pop.querySelector('[data-a="ok"]').onclick = () => closeNotePop();
      pop.querySelector('[data-a="del"]').onclick = () => {
        notes = notes.filter(n => n !== note); save();
        m.replaceWith(...m.childNodes); root.normalize();
        closeNotePop();
      };
      document.body.append(pop);
      const rc = m.getBoundingClientRect(), pw = pop.offsetWidth, ph = pop.offsetHeight;
      let left = Math.min(Math.max(8, rc.left), innerWidth - pw - 8);
      let top = rc.bottom + 8;
      if (top + ph > innerHeight - 8) top = Math.max(8, rc.top - ph - 8);
      pop.style.left = left + "px"; pop.style.top = top + "px";
      if (isNew || !note.text) ta.focus();
      setTimeout(() => document.addEventListener("mousedown", outside), 0);
      function outside(ev) { if (!pop.contains(ev.target)) closeNotePop(); }
      pop._off = () => document.removeEventListener("mousedown", outside);
    }
  }
  function closeNotePop() {
    document.querySelectorAll(".note-pop").forEach(p => { p._off?.(); p.remove(); });
  }

  // which question numbers a group contains
  function groupQs(g) {
    if (g.type === "html") return [...g.html.matchAll(/\[\[(\d+)\]\]/g)].map(m => +m[1]);
    if (g.type === "multi") return g.qs.slice();
    return g.items.map(i => i.q);
  }
  const sectionQs = (sec) => sec.groups.flatMap(groupQs);
  const QUESTION_TYPE_OVERRIDES = {};

  const MATCHING_LABEL_OVERRIDES = {
    "13:2:listening:3": "Matching comments",
    "13:3:listening:2": "Matching benefits",
    "13:3:listening:3": "Matching problems",
    "13:4:listening:2": "Matching information",
    "14:1:listening:2": "Matching policy details",
    "14:1:listening:3": "Matching decisions",
    "14:2:listening:3": "Matching actions",
    "14:3:listening:2": "Matching people to outcomes",
    "14:3:listening:3": "Matching people to problems",
    "14:4:listening:1": "Matching facility details",
    "14:4:listening:2": "Matching excursion details",
    "14:4:listening:3": "Matching comments",
    "15:1:listening:3": "Matching research findings",
    "15:2:listening:3": "Matching novels to topics",
    "15:3:listening:3": "Matching decisions",
    "15:4:listening:3": "Matching people to topics",
    "16:2:listening:2": "Matching service details",
    "16:3:listening:2": "Matching job details",
    "16:4:listening:3": "Matching opinions",
    "17:1:listening:3": "Matching opinions",
    "17:2:listening:2": "Matching activities to locations",
    "17:2:listening:3": "Matching opinions",
    "17:3:listening:2": "Matching activity details",
    "17:3:listening:3": "Matching skill features",
    "17:4:listening:2": "Matching staff-retention methods to hotels",
    "17:4:listening:3": "Matching comments",
    "204:3:listening:2": "Matching collection information",
    "204:3:listening:3": "Matching analysis methods to features",
    "204:5:listening:2": "Matching building purposes",
    "204:5:listening:3": "Matching student comments",
    "204:6:listening:2": "Matching fire-safety comments",
    "204:6:listening:3": "Matching pigeon features",
    "204:7:listening:3": "Matching farmers' attitudes",
    "204:8:listening:3": "Matching interview problems",
    "204:10:listening:2": "Matching site information",
    "204:10:listening:3": "Matching writers' uses of walking",
    "204:1:listening:1": "Matching hotel details",
    "202:1:listening:3": "Matching recommendations to tasks",
    "202:2:listening:2": "Matching organisations to roles",
    "202:3:listening:3": "Matching statements to situations",
    "202:4:listening:1": "Matching museums to themes",
    "202:4:listening:2": "Matching locations to features",
    "202:4:listening:3": "Matching suggestions to topics",
    "202:5:listening:3": "Matching tools to tasks",
    "202:5:listening:4": "Matching speakers to opinions",
    "202:6:listening:3": "Matching research components to descriptions",
    "202:8:listening:3": "Matching pictures to descriptions",
    "202:9:listening:3": "Matching project aspects to opinions",
    "202:10:listening:2": "Matching statements to choirs",
    "202:10:listening:3": "Matching countries to attractions"
  };

  function questionTypeLabels(sec, book, test, skill, part) {
    const labels = [];
    const add = (label) => { if (!labels.includes(label)) labels.push(label); };
    const sectionOverride = QUESTION_TYPE_OVERRIDES[`${book.id}:${test.n}:${skill}:${part}`];
    if (sectionOverride) return [...new Set(sectionOverride)];
    for (const [groupIndex, g] of (sec.groups || []).entries()) {
      const groupOverride = QUESTION_TYPE_OVERRIDES[`${book.id}:${test.n}:${skill}:${part}:${groupIndex + 1}`];
      if (groupOverride) {
        for (const label of groupOverride) add(label);
        continue;
      }
      const instr = String(g.instr || "").replace(/<[^>]*>/g, " ").replace(/&nbsp;/gi, " ").toLowerCase();
      const detail = `${instr} ${String(g.heading || "").toLowerCase()} ${String(g.text || "").replace(/<[^>]*>/g, " ").toLowerCase()}`;
      if (/heading|headings/.test(detail) && /match|choose|list/.test(detail)) add("Matching headings");
      else if (/which paragraph|which section|paragraph contains|section contains|match.*information|information.*paragraph|match.*paragraph|match.*section/.test(detail)) add("Matching information");
      else if (/sentence endings|correct ending|match.*ending/.test(detail)) add("Matching sentence endings");
      else if (/match.*(person|people|researcher|expert|feature|statement)|which person|who.*agree|who.*believe/.test(detail)) add("Matching features");
      else if (/true.*false.*not given|true.*false.*no information|agree with the information/.test(detail)) add("True / False / Not Given");
      else if (/yes.*no.*not given|agree with the claims|views of the writer/.test(detail)) add("Yes / No / Not Given");
      else if (/label.*(map|plan)|(map|plan).*label/.test(detail)) add("Map / plan labelling");
      else if (/label.*diagram|diagram.*label/.test(detail)) add("Diagram labelling");
      else if (/complete.*(notes|form|table|flow.?chart|summary|sentences|sentence|record|outline)/.test(detail)) {
        let kind = detail.match(/(notes|form|table|flow.?chart|summary|sentences|sentence|record|outline)/)?.[1] || "";
        kind = kind.replace(/[-\s]?chart$/, " chart").replace(/sentences/, "sentence").replace(/\s+/g, " ").trim();
        add(kind ? `${kind[0].toUpperCase()}${kind.slice(1)} completion` : "Completion");
      } else if (/short.?answer|answer the questions below/.test(detail)) add("Short-answer questions");
      else if (g.type === "mcq") add("Multiple choice");
      else if (g.type === "multi") add("Multiple choice (select more than one)");
      else if (g.type === "choice") add("Multiple choice");
      else if (g.type === "match") add("Matching features");
      else if (g.type === "html") add("Gap-fill completion");
    }
    const specificMatch = MATCHING_LABEL_OVERRIDES[`${book.id}:${test.n}:${skill}:${part}`];
    if (specificMatch) {
      const genericIndex = labels.indexOf("Matching features");
      if (genericIndex >= 0) labels[genericIndex] = specificMatch;
      else add(specificMatch);
    }
    return labels;
  }

  function questionTypeCategory(label) {
    if (/^matching headings/i.test(label)) return "Matching headings";
    if (/^matching information/i.test(label)) return "Matching information";
    if (/^matching sentence endings/i.test(label)) return "Matching sentence endings";
    if (/^matching/i.test(label)) return "Matching features";
    if (/^true \/ false \/ not given/i.test(label)) return "True / False / Not Given";
    if (/^yes \/ no \/ not given/i.test(label)) return "Yes / No / Not Given";
    if (/^multiple choice \(select more than one\)/i.test(label)) return "Multiple choice (select more than one)";
    if (/^multiple choice/i.test(label)) return "Multiple choice";
    return label;
  }

  function questionTypeLabelsForGroup(group, book, test, skill, part, groupIndex) {
    const key = `${book.id}:${test.n}:${skill}:${part}:${groupIndex + 1}`;
    const override = QUESTION_TYPE_OVERRIDES[key];
    if (override) return [...new Set(override.map(questionTypeCategory))];
    const sectionOverride = QUESTION_TYPE_OVERRIDES[`${book.id}:${test.n}:${skill}:${part}`];
    const sectionTypes = [...new Set((sectionOverride || []).map(questionTypeCategory))];
    const labels = questionTypeLabels({ groups: [group] }, { id: 0 }, { n: 0 }, skill, 0)
      .map(questionTypeCategory);
    if (labels.length === 1 && ["Gap-fill completion", "Completion"].includes(labels[0])) {
      return sectionTypes.length === 1 ? sectionTypes : [];
    }
    return [...new Set(labels)];
  }

  // ---------- home ----------
  // ---------- progress, streak, daily missions & score history helpers ----------
  const dateKey = (d = new Date()) => {
    const y = d.getFullYear(), m = String(d.getMonth() + 1).padStart(2, "0"), day = String(d.getDate()).padStart(2, "0");
    return `${y}-${m}-${day}`;
  };
  const today = () => dateKey(new Date());
  const MILESTONES = [
    { d: 1, icon: "🌱", title: "Yeahhhh nay Mập học rùi nè 🥺💗", desc: "Hoàn thành ngày học đầu tiên" },
    { d: 3, icon: "🔥", title: "Giỏi quáaa rùi Mậppp 😭💕", desc: "Giữ chuỗi 3 ngày liên tiếp" },
    { d: 7, icon: "🌸", title: "1 tuần luôn wowwww, em giỏi lắmmm 🥺💖", desc: "7 ngày học không nghỉ" },
    { d: 14, icon: "🎀", title: "Mập chăm quá Mập ơi anh yêu emmm 😭❤️", desc: "2 tuần bền bỉ luyện IELTS" },
    { d: 21, icon: "💎", title: "3 tuần luôn em giỏi quá huhu anh yêu em nhất 😭💗", desc: "21 ngày kiên trì mỗi ngày" },
    { d: 30, icon: "👑", title: "CHĂM ĐIÊN LUÔN I LOVE YOU SO MUCH 😭❤️‍🔥💖", desc: "30 ngày rực rỡ cùng IELTS" }
  ];

  // Cumulative mission targets per level:
  // Mission 1: 4 Listening parts, 2 Reading passages, 0 Writing
  // Mission 2: 6 Listening parts (4/6), 3 Reading passages (2/3), 1 Writing Task 1 (0/1)
  // Mission 3: 8 Listening parts (6/8), 4 Reading passages (3/4), 2 Writing tasks (1/2)
  // Mission k: (4 + 2*(k-1)) Listening, (2 + (k-1)) Reading, (k-1) Writing
  const MISSION_EMOJIS = ["🔥", "⭐", "🌸", "💎", "👑", "🚀", "🦄"];
  function missionEmoji(lvl) {
    if (lvl <= 0) return "🔥";
    return MISSION_EMOJIS[Math.min(lvl, MISSION_EMOJIS.length - 1)];
  }
  function missionSpec(lvl) {
    const k = Math.max(1, lvl);
    const l = 4 + 2 * (k - 1);
    const r = 2 + (k - 1);
    const w = k - 1;
    const wTitle = w === 1 ? "1 bài Writing Task 1" : `${w} bài Writing (Task 1 / Task 2)`;
    return { level: k, emoji: missionEmoji(k), l, r, w, wTitle };
  }
  function completedMissionLevel(dayObj) {
    if (!dayObj) return 0;
    const l = (dayObj.lParts || []).length;
    const r = (dayObj.rPassages || []).length;
    const w = dayObj.wTasks || 0;
    let lvl = 0;
    while (true) {
      const sp = missionSpec(lvl + 1);
      if (l >= sp.l && r >= sp.r && w >= sp.w) lvl++;
      else break;
    }
    if (lvl === 0 && dayObj.rewarded) return 1;
    return lvl;
  }

  function getShields() {
    const v = store.get("ielts:shields", null);
    if (v == null) { store.set("ielts:shields", 1); return 1; } // start with 1 free shield so she feels protected
    return v;
  }
  function markToday() {
    const t = today();
    const days = store.get("ielts:days", []);
    if (!days.includes(t)) { days.push(t); store.set("ielts:days", days.slice(-400)); }
    streakInfo(); // update best streak & shield state
  }
  function dailyState(day = today()) {
    const all = store.get("ielts:daily", {});
    const cur = Object.assign({ lParts: [], rPassages: [], wTasks: 0, maxLevel: 0, rewarded: false }, all[day] || {});
    return { all, cur };
  }
  function checkMissionLevelUp(all, cur, t) {
    const newLvl = completedMissionLevel(cur);
    const prevMax = cur.maxLevel || (cur.rewarded ? 1 : 0);
    let leveledUp = false;
    if (newLvl > prevMax) {
      const gained = newLvl - prevMax;
      cur.maxLevel = newLvl;
      cur.rewarded = true;
      leveledUp = true;
      store.set("ielts:shields", Math.min(3, getShields() + gained));
    }
    all[t] = cur;
    store.set("ielts:daily", all);
    return leveledUp;
  }
  function recordCompletion(book, test, skill, only, right, total, tries, groupIndex = null) {
    markToday();
    const t = today();
    const { all, cur } = dailyState(t);
    const secs = skill === "listening" ? test.listening.parts : test.reading.passages;
    const keys = only == null ? secs.map((_, i) => `${book.id}:${test.n}:p${i + 1}`) : groupIndex != null ? [] : [`${book.id}:${test.n}:p${only + 1}`];
    const target = skill === "listening" ? cur.lParts : cur.rPassages;
    for (const k of keys) if (!target.includes(k)) target.push(k);
    const missionJustDone = checkMissionLevelUp(all, cur, t);

    // Record in score history log
    const hist = store.get("ielts:history", []);
    const id = `${book.id}:${test.n}:${skill}` + (only == null ? "" : `:p${only + 1}${groupIndex == null ? "" : `:g${groupIndex + 1}`}`);
    const idx = hist.findIndex(x => x.id === id);
    const previous = idx >= 0 ? hist[idx] : null;
    const entry = {
      id, bookId: book.id, bookTitle: book.title, test: test.n, skill,
      part: only == null ? null : only + 1,
      partTitle: only == null ? "Full test" : `${secs[only]?.title || `${skill === "listening" ? "Part" : "Passage"} ${only + 1}`}${groupIndex == null ? "" : ` · Questions ${groupQs(secs[only]?.groups?.[groupIndex] || {}).join("–")}`}`,
      right, firstRight: previous?.firstRight ?? right, total, tries: tries || 1, ts: Date.now(), date: t
    };
    if (idx >= 0) hist[idx] = entry; else hist.unshift(entry);
    store.set("ielts:history", hist.slice(0, 500));
    if (missionJustDone) setTimeout(() => fireworks(), 300);
  }
  function dayStatusFor(d, sInfo, dailyAll) {
    const k = dateKey(d), iso = d.toISOString().slice(0, 10);
    const dayObj = dailyAll[k] || dailyAll[iso];
    const mLvl = completedMissionLevel(dayObj);
    const shielded = sInfo.shieldDays.has(k);
    const studied = sInfo.days.has(k) || sInfo.days.has(iso) || mLvl > 0 || (dayObj?.wTasks > 0) || shielded;
    const emoji = mLvl > 0 ? missionEmoji(mLvl) : studied ? "🔥" : "○";
    const title = mLvl > 0 ? `Hoàn thành Mission ${mLvl} (${emoji})` : shielded ? "Đã giữ lửa bằng 1 khiên bảo vệ (🔥 -1🛡️)" : studied ? "Đã học (🔥)" : "Chưa học";
    return { studied, mLvl, shielded, emoji, title };
  }
  function streakInfo() {
    const rawDays = store.get("ielts:days", []);
    const days = new Set(rawDays);
    const shieldDays = new Set(store.get("ielts:shieldDays", []));
    let shields = getShields();
    const t = today();
    const studiedToday = days.has(t);
    let n = 0;
    const d = new Date();
    if (!studiedToday) d.setDate(d.getDate() - 1);
    while (true) {
      const k = dateKey(d), iso = d.toISOString().slice(0, 10);
      if (days.has(k) || days.has(iso) || shieldDays.has(k)) {
        n++;
        d.setDate(d.getDate() - 1);
      } else {
        // check if the day right before this missed day was studied — if so, auto-use a shield to save her streak!
        const prev = new Date(d); prev.setDate(prev.getDate() - 1);
        const pk = dateKey(prev), piso = prev.toISOString().slice(0, 10);
        if (shields > 0 && (days.has(pk) || days.has(piso))) {
          shields--;
          shieldDays.add(k);
          store.set("ielts:shields", shields);
          store.set("ielts:shieldDays", [...shieldDays].slice(-200));
          n++;
          d.setDate(d.getDate() - 1);
        } else break;
      }
    }
    const best = Math.max(n, store.get("ielts:bestStreak", 0));
    if (best !== store.get("ielts:bestStreak", 0)) store.set("ielts:bestStreak", best);
    const nextM = MILESTONES.find(m => m.d > n) || MILESTONES[MILESTONES.length - 1];
    return { streak: n, best, shields, studiedToday, days, shieldDays, nextM };
  }
  function streak() { return streakInfo().streak; }

  function sectionAvailabilityIssues(test, skill, section) {
    const qs = sectionQs(section);
    const answers = test[skill]?.answers || {};
    const issues = [];
    if (!qs.length || qs.some(q => answers[q] == null || String(answers[q]).trim() === "")) issues.push("Thiếu đáp án");
    if (skill === "listening" && !section.audio?.trim()) issues.push("Thiếu audio");
    if (section.dataMismatchWarning) issues.push("Nội dung cần xác minh");
    return issues;
  }
  function missionSectionReady(test, skill, section) {
    return sectionAvailabilityIssues(test, skill, section).length === 0;
  }
  function mismatchWarning(test, skill, section) {
    const sections = section ? [section] : (skill === "listening" ? test[skill].parts : test[skill].passages);
    const warnings = sections.flatMap((sec, i) => sec.dataMismatchWarning
      ? [{ label: `${skill === "listening" ? "Part" : "Passage"} ${section ? "" : i + 1}`, text: sec.dataMismatchWarning }]
      : []);
    if (!warnings.length) return "";
    if (section) return `<span class="mismatch-warning">⚠ Nội dung cần kiểm tra: ${esc(warnings[0].text)}</span>`;
    const labels = warnings.map(w => w.label).join(", ");
    return `<span class="mismatch-warning mismatch-summary">⚠ Cần kiểm tra nội dung ở ${labels}.</span>`;
  }
  function availabilityWarning(test, skill, section) {
    const sections = section ? [section] : (skill === "listening" ? test[skill].parts : test[skill].passages);
    const issues = [...new Set(sections.flatMap(sec => sectionAvailabilityIssues(test, skill, sec)))];
    const availability = issues.length ? `<span class="availability-warning">⚠ ${esc(issues.join(" · "))}</span>` : "";
    return [mismatchWarning(test, skill, section), availability].filter(Boolean).join("");
  }

  function pickNextForSkill(sk, preferFull) {
    const freshPart = [], freshFull = [];
    const history = new Set(store.get("ielts:history", []).map(x => x.id));
    const completedParts = new Set(Object.values(store.get("ielts:daily", {})).flatMap(day =>
      (sk === "listening" ? day.lParts : day.rPassages) || []));
    const hasAnswer = value => Array.isArray(value) ? value.some(hasAnswer) : value != null && String(value).trim() !== "";
    const completed = saved => saved && (saved.score != null || saved.firstScore != null || saved.firstTryDone === true ||
      saved.tries > 0 || saved.checked === true || saved.revealed === true);
    const hasProgress = (saved, qs) => saved && (completed(saved) || qs.some(q =>
      hasAnswer(saved.answers?.[q]) || hasAnswer(saved.answers?.["m" + q]) ||
      typeof saved.marks?.[q] === "boolean" || typeof saved.firstMarks?.[q] === "boolean" || hasAnswer(saved.wrongEver?.[q])));
    for (const b of books) for (const t of b.tests) {
      if (!t[sk]) continue;
      const base = `${b.id}:${t.n}:${sk}`;
      const full = store.get(`ielts:${base}`, null);
      const secs = sk === "listening" ? t[sk].parts : t[sk].passages;
      const ready = secs.map(sec => missionSectionReady(t, sk, sec));
      const used = secs.map((sec, i) => {
        const part = `${base}:p${i + 1}`;
        const qs = sectionQs(sec);
        const savedPart = store.get(`ielts:${part}`, null);
        return history.has(base) || history.has(part) || completedParts.has(`${b.id}:${t.n}:p${i + 1}`) ||
          hasProgress(full, qs) || hasProgress(savedPart, qs) || Object.values(savedPart?.answers || {}).some(hasAnswer);
      });
      const href = `#/${b.id}/${t.n}/${sk}`;
      if (used.length && used.every((taken, i) => !taken && ready[i])) freshFull.push(href);
      used.forEach((taken, i) => { if (!taken && ready[i]) freshPart.push(`${href}/p${i + 1}`); });
    }
    return (preferFull ? freshFull[0] : freshPart[0]) || null;
  }

  function overallStats() {
    let done = 0, right = 0, total = 0;
    for (const b of books) for (const t of b.tests) for (const sk of ["listening", "reading"]) {
      if (!t[sk]) continue;
      partScores(b, t, sk).forEach((x) => { if (x) { done++; right += x.right; total += x.total; } });
    }
    return { done, pct: total ? Math.round(right / total * 100) : null, errors: Object.keys(store.get("ielts:errlog", {})).length };
  }
  function greeting() {
    const hr = new Date().getHours();
    return hr < 11 ? "Chào buổi sáng" : hr < 14 ? "Chào buổi trưa" : hr < 18 ? "Chào buổi chiều" : "Chào buổi tối";
  }
  const CHEERS = ["Mỗi ngày một part thôi là giỏi lắm rồi 💪", "Hôm nay mình phá đảo một đề nhé! 🎀", "Sai là để nhớ lâu hơn đó ✨",
                  "Band 7 đang chờ Mập ở phía trước 🌸", "Nghe kỹ, đọc chậm, chắc từng câu nha 🌷"];

  function openStreakModal() {
    const info = streakInfo();
    const dailyAll = store.get("ielts:daily", {});
    const days28 = [];
    const wnames = ["CN", "T2", "T3", "T4", "T5", "T6", "T7"];
    for (let i = 27; i >= 0; i--) {
      const d = new Date(); d.setDate(d.getDate() - i);
      const st = dayStatusFor(d, info, dailyAll);
      days28.push({ label: d.getDate() + "/" + (d.getMonth() + 1), w: wnames[d.getDay()], ...st, isToday: i === 0 });
    }
    const m = h(`<div class="modal"><div class="modal-card streak-modal">
      <div class="sm-head">
        <div class="sm-flame">🔥 <b>${info.streak}</b> ngày liên tiếp</div>
        <div class="sm-sub">🏆 Kỷ lục: <b>${info.best} ngày</b> · 🛡️ Khiên bảo vệ: <b>${info.shields}/3</b></div>
      </div>
      <div class="sm-tip">💡 <b>Ý nghĩa biểu tượng mỗi ngày:</b><br>
        <b>🔥</b> Đã học & giữ chuỗi · <b>⭐</b> Xong Mission 1 · <b>🌸</b> Xong Mission 2 · <b>💎</b> Xong Mission 3 · <b>👑</b> Xong Mission 4+<br>
        🛡️ Nếu Mập lỡ nghỉ 1 ngày, <b>1 Khiên bảo vệ</b> sẽ tự động trừ để ngày đó vẫn giữ lửa <b>🔥</b>!</div>
      <h4 class="sm-sec">📅 Lịch học 28 ngày qua</h4>
      <div class="cal28">${days28.map(d => `<div class="cday${d.studied ? " on" : ""}${d.mLvl > 0 ? " m" + Math.min(4, d.mLvl) : ""}${d.isToday ? " today" : ""}" title="${d.label}: ${d.title}">
        <span class="cw">${d.w}</span>
        <span class="ci">${d.emoji === "○" ? "·" : d.emoji}</span>
        <span class="cd">${d.label}</span>
      </div>`).join("")}</div>
      <h4 class="sm-sec">🏅 Bộ sưu tập huy hiệu của Mập</h4>
      <div class="badge-grid">${MILESTONES.map(ms => {
        const unlocked = info.best >= ms.d;
        return `<div class="ms-badge${unlocked ? " unlocked" : ""}">
          <div class="ms-ic">${unlocked ? ms.icon : "🔒"}</div>
          <div><b>${ms.title}</b><small>${ms.desc} (${ms.d} ngày)</small></div>
        </div>`;
      }).join("")}</div>
      <button class="pick-close">Đóng</button>
    </div></div>`);
    m.onclick = (e) => { if (e.target === m || e.target.closest(".pick-close")) m.remove(); };
    document.body.append(m);
  }

  function renderHome(app) {
    document.title = "IELTS cho Mập";
    const st = overallStats(), sInfo = streakInfo(), sk = sInfo.streak, last = store.get("ielts:last", null);
    const { cur: todayMission } = dailyState(today());
    const dailyAll = store.get("ielts:daily", {});
    const doneLevel = completedMissionLevel(todayMission);
    const activeLevel = doneLevel + 1;
    const cheer = CHEERS[new Date().getDate() % CHEERS.length];
    const avail = books.filter(b => ALL_BOOKS.includes(b.id));
    let tab = store.get("ielts:tab", avail[0]?.id);
    if (!avail.some(b => b.id === tab)) tab = avail[0]?.id;

    // 7-day strip
    const wnames = ["CN", "T2", "T3", "T4", "T5", "T6", "T7"];
    const week7 = [];
    for (let i = 6; i >= 0; i--) {
      const d = new Date(); d.setDate(d.getDate() - i);
      const dst = dayStatusFor(d, sInfo, dailyAll);
      week7.push({ w: i === 0 ? "H.nay" : wnames[d.getDay()], ...dst, isToday: i === 0 });
    }
    const msPct = Math.min(100, Math.round(sk / sInfo.nextM.d * 100));
    const todaySt = week7[week7.length - 1];

    const wrap = h(`<div class="home2">
      <header class="topnav">
        <a class="brand" href="#/"><img src="assets/logo-cut.png" alt=""><span>IELTS cho Mập</span></a>
        <nav>
          <a href="#/" class="on">🏠 Trang chủ</a>
          <a href="#/scores">📊 Lịch sử điểm</a>
          <a href="#/errors">📒 Sổ lỗi sai</a>
        </nav>
      </header>

      <section class="hero2">
        <div class="hero-text">
          <div class="hello">${greeting()}, <b>Mập</b>!</div>
          <h1>Học IELTS<br>mà vui như <span>đi chơi</span> 🌸</h1>
          <p class="cheer">${cheer}</p>
          <div class="hero-cta">
            ${last ? `<a class="cta primary" href="${esc(last.hash)}">▶ Học tiếp: ${esc(last.label)}</a>` : `<a class="cta primary" href="#library">▶ Bắt đầu học</a>`}
            <button class="cta" data-a="random">🎲 Luyện ngẫu nhiên</button>
          </div>
        </div>
        <div class="hero-art">
          <div class="blob"></div>
          <img src="assets/logo-cut.png" alt="Hello Kitty">
          <span class="spark s1">✦</span><span class="spark s2">✧</span><span class="spark s3">✦</span>
        </div>
      </section>

      <section class="stats2">
        <div class="stat2 c1" data-a="streak-modal" style="cursor:pointer" title="Bấm để xem huy hiệu & lịch học"><div class="big">${sk}<small> ngày</small></div><div class="lbl">${todaySt.emoji === "○" ? "🔥" : todaySt.emoji} Chuỗi ngày học · 🛡️${sInfo.shields} →</div></div>
        <a class="stat2 c2" href="#/scores"><div class="big">${st.done}</div><div class="lbl">📝 Phần đã làm →</div></a>
        <a class="stat2 c3" href="#/scores"><div class="big">${st.pct == null ? "–" : st.pct + "<small>%</small>"}</div><div class="lbl">🎯 Tỉ lệ đúng & Điểm →</div></a>
        <a class="stat2 c4" href="#/errors"><div class="big">${st.errors}</div><div class="lbl">📒 Lỗi đã ghi →</div></a>
      </section>

      <section class="habit-grid">
        <div class="habit-card streak-card">
          <div class="hc-top">
            <div>
              <span class="hc-badge ${todaySt.studied ? "ok" : "warn"}">${doneLevel > 0 ? `${missionEmoji(doneLevel)} Đã xong Mission ${doneLevel} hôm nay!` : todaySt.studied ? "🔥 Đã học & giữ chuỗi hôm nay!" : "⚡ Hôm nay Mập chưa học nè!"}</span>
              <h3>🔥 Chuỗi ${sk} ngày học liên tiếp</h3>
            </div>
            <button class="hc-link" data-a="streak-modal">🏅 Huy hiệu & Lịch →</button>
          </div>
          <div class="week-strip">
            ${week7.map(d => `<div class="wday${d.studied ? " on" : ""}${d.mLvl > 0 ? " m" + Math.min(4, d.mLvl) : ""}${d.isToday && !d.studied ? " pulse" : ""}" title="${d.title}">
              <div class="wi">${d.emoji}</div>
              <span>${d.w}</span>
            </div>`).join("")}
          </div>
          <div class="emoji-legend">
            <span>🔥 Đã học</span><span>⭐ Mission 1</span><span>🌸 Mission 2</span><span>💎 Mission 3</span><span>👑 Mission 4+</span>
          </div>
          <div class="ms-bar-wrap">
            <div class="ms-bar-lbl"><span>Cột mốc: <b>${sInfo.nextM.icon} ${sInfo.nextM.title}</b> (${sk}/${sInfo.nextM.d} ngày)</span><span>🛡️ ${sInfo.shields} khiên · 🏆 Kỷ lục ${sInfo.best} ngày</span></div>
            <div class="ms-bar"><i style="width:${msPct}%"></i></div>
          </div>
        </div>

        <div class="habit-card mission-card">
          <div class="hc-top">
            <div>
              <span class="hc-badge ${doneLevel > 0 ? "ok" : ""}" data-el="m-status"></span>
              <h3 data-el="m-heading"></h3>
            </div>
            <div class="m-tabs" data-el="m-tabs"></div>
          </div>
          <div class="mission-list" data-el="m-list"></div>
        </div>
      </section>

      <section class="library" id="library">
        <div class="lib-head"><h2>Thư viện đề</h2><div class="lib-groups"></div></div>
        <input type="search" class="lib-search" placeholder="🔍 Tìm bài theo tên, vd. The fashion industry">
        <div class="lib-search-results"></div>
        <div class="tabs2 lib-subtabs"></div>
        <div class="lib-body"></div>
      </section>

      <footer class="foot2">Made with 💗 cho Mập · cố lên nha!</footer>
    </div>`);
    wrap.querySelectorAll('[data-a="streak-modal"]').forEach(el => el.onclick = openStreakModal);

    // Progressive Daily Missions card (Mission 1 -> Mission 2 -> Mission 3 -> Mission 4+)
    let viewLevel = activeLevel;
    function drawMissionCard() {
      const { all, cur } = dailyState(today());
      const curDoneLvl = completedMissionLevel(cur);
      const sp = missionSpec(viewLevel);
      const rawL = cur.lParts.length, rawR = cur.rPassages.length, rawW = cur.wTasks || 0;
      const doneL = Math.min(sp.l, rawL), doneR = Math.min(sp.r, rawR), doneW = Math.min(sp.w, rawW);
      const isLvlDone = viewLevel <= curDoneLvl;

      const statusEl = wrap.querySelector('[data-el="m-status"]');
      statusEl.className = "hc-badge" + (isLvlDone ? " ok" : "");
      statusEl.textContent = isLvlDone
        ? `${sp.emoji} Đã hoàn thành Mission ${sp.level}!`
        : curDoneLvl > 0
          ? `${missionEmoji(curDoneLvl)} Đã xong M${curDoneLvl} · Đang chinh phục Mission ${sp.level}`
          : `🎯 Đang làm Mission ${sp.level}`;

      wrap.querySelector('[data-el="m-heading"]').textContent = `${sp.emoji} Mission ${sp.level} hôm nay`;

      const maxTab = Math.max(4, curDoneLvl + 2, viewLevel);
      const tabsBox = wrap.querySelector('[data-el="m-tabs"]');
      tabsBox.replaceChildren();
      for (let lv = 1; lv <= maxTab; lv++) {
        const lsp = missionSpec(lv);
        const done = lv <= curDoneLvl;
        const btn = h(`<button class="m-tab${lv === viewLevel ? " on" : ""}${done ? " done" : ""}" title="Mission ${lv}: ${lsp.l} Listening parts, ${lsp.r} Reading passages${lsp.w ? `, ${lsp.w} Writing` : ""}">${done ? "✓ " : ""}${lsp.emoji} M${lv}</button>`);
        btn.onclick = () => { viewLevel = lv; drawMissionCard(); };
        tabsBox.append(btn);
      }

      const listBox = wrap.querySelector('[data-el="m-list"]');
      const nextLPart = pickNextForSkill("listening", false);
      const nextLFull = pickNextForSkill("listening", true);
      const nextReading = pickNextForSkill("reading", false);
      listBox.innerHTML = `
        <div class="m-item${doneL >= sp.l ? " done" : ""}">
          <div class="m-ic">🎧</div>
          <div class="m-body">
            <div class="m-title"><b>${sp.l === 4 ? "1 đề Listening full (hoặc 4 parts)" : `${sp.l} Listening parts`}</b> <small>${sp.level > 1 ? `(+2 parts so với M${sp.level - 1})` : "(1 full test = 4 parts)"}</small></div>
            <div class="m-segs">${Array.from({ length: sp.l }, (_, i) => `<i class="${i < doneL ? "on" : ""}"></i>`).join("")}<span>${doneL}/${sp.l} parts</span></div>
          </div>
          ${doneL >= sp.l ? `<span class="m-done-tag">✓ ${doneL}/${sp.l}</span>` : `<div class="m-acts">${nextLPart ? `<a class="m-btn" data-next-skill="listening" href="${nextLPart}">Làm 1 part</a>` : `<span>Đã luyện hết các phần</span>`}${nextLFull ? `<a class="m-btn full" data-next-skill="listening" data-next-full="true" href="${nextLFull}">Full test</a>` : `<span>Không còn đề full chưa làm</span>`}</div>`}
        </div>
        <div class="m-item${doneR >= sp.r ? " done" : ""}">
          <div class="m-ic">📖</div>
          <div class="m-body">
            <div class="m-title"><b>${sp.r} bài Reading passage</b> <small>${sp.level > 1 ? `(+1 passage so với M${sp.level - 1})` : "(từng phần hoặc full test)"}</small></div>
            <div class="m-segs">${Array.from({ length: sp.r }, (_, i) => `<i class="${i < doneR ? "on" : ""}"></i>`).join("")}<span>${doneR}/${sp.r} passages</span></div>
          </div>
          ${doneR >= sp.r ? `<span class="m-done-tag">✓ ${doneR}/${sp.r}</span>` : `<div class="m-acts">${nextReading ? `<a class="m-btn" data-next-skill="reading" href="${nextReading}">Làm 1 bài →</a>` : `<span>Đã luyện hết các bài đọc</span>`}</div>`}
        </div>
        ${sp.w > 0 ? `<div class="m-item${doneW >= sp.w ? " done" : ""}">
          <div class="m-ic">✍️</div>
          <div class="m-body">
            <div class="m-title"><b>${sp.wTitle}</b> <small>(viết ở ngoài · bấm để đánh dấu)</small></div>
            <div class="m-segs">${Array.from({ length: sp.w }, (_, i) => `<i class="${i < doneW ? "on" : ""}"></i>`).join("")}<span>${doneW}/${sp.w} bài</span></div>
          </div>
          <div class="m-acts">
            ${doneW > 0 ? `<button class="m-btn ghost" data-w="-1" title="Giảm 1 bài">−</button>` : ""}
            <button class="m-btn ${doneW >= sp.w ? "done-btn" : "tick-btn"}" data-w="tick">
              ${doneW >= sp.w ? `✅ Đã viết (${doneW}/${sp.w})` : `⬜ Đánh dấu đã viết (${doneW}/${sp.w})`}
            </button>
          </div>
        </div>` : `<div class="m-next-hint">💡 Hoàn thành <b>Mission 1 (⭐)</b> sẽ mở khoá <b>Mission 2 (🌸)</b>: 4/6 Listening parts · 2/3 Reading passages · 0/1 Writing Task 1!</div>`}
      `;

      listBox.querySelectorAll("[data-next-skill]").forEach(link => link.onclick = e => {
        e.preventDefault();
        const next = pickNextForSkill(link.dataset.nextSkill, link.dataset.nextFull === "true");
        if (next) location.hash = next;
        else drawMissionCard();
      });
      listBox.querySelectorAll("[data-w]").forEach(btn => btn.onclick = () => {
        const { all: a2, cur: c2 } = dailyState(today());
        if (btn.dataset.w === "-1") {
          c2.wTasks = Math.max(0, (c2.wTasks || 0) - 1);
        } else {
          markToday();
          c2.wTasks = (c2.wTasks || 0) < sp.w ? (c2.wTasks || 0) + 1 : Math.max(0, sp.w - 1);
        }
        const leveled = checkMissionLevelUp(a2, c2, today());
        if (leveled) {
          fireworks();
          renderHome(app);
        } else {
          renderHome(app);
        }
      });
    }
    drawMissionCard();

    // book groups (Cambridge / VOL / Recent Tests) + book subtabs
    const groupsEl = wrap.querySelector(".lib-groups"), tabsEl = wrap.querySelector(".lib-subtabs"), body = wrap.querySelector(".lib-body");
    const ICON = { listening: "🎧", reading: "📖", writing: "✍️", speaking: "🗣️" };

    // search every Reading passage and Listening part by its title, across all books
    const searchInp = wrap.querySelector(".lib-search"), searchOut = wrap.querySelector(".lib-search-results");
    const fold = (x) => String(x || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[‘’'"“”]/g, "").replace(/\s+/g, " ").trim();
    function drawSearch() {
      const q = fold(searchInp.value);
      const searching = q.length >= 2;
      wrap.querySelector("#library").classList.toggle("searching", searching);
      if (!searching) { searchOut.replaceChildren(); return; }
      const hits = [];
      for (const b of books) for (const t of b.tests) for (const sk of ["reading", "listening"]) {
        const secs = sk === "reading" ? t.reading?.passages : t.listening?.parts;
        (secs || []).forEach((sec, i) => {
          const title = sec.title || "";
          if (!fold(title).includes(q) && !fold(t.name).includes(q)) return;
          const part = sk === "reading" ? `Passage ${i + 1}` : `Part ${i + 1}`;
          hits.push(`<a class="qtype-result" href="#/${b.id}/${t.n}/${sk}/p${i + 1}"><small>${esc(bookFull(b.id))} · ${esc(testName(t))} · ${ICON[sk]} ${SKILL_NAMES[sk]} · ${part}</small><b>${esc(title || part)}</b></a>`);
        });
      }
      searchOut.innerHTML = hits.length
        ? `<div class="qtype-results-head"><h3>${hits.length} kết quả</h3></div><div class="qtype-results">${hits.join("")}</div>`
        : `<p class="lib-search-empty">Không tìm thấy bài nào tên “${esc(searchInp.value.trim())}”.</p>`;
    }
    searchInp.oninput = drawSearch;
    let curGrp = BOOK_GROUPS.find(g => g.ids.includes(tab)) || BOOK_GROUPS[0];
    let typeMode = false, selectedType = null, typeSource = "all", typeSkill = "reading", typeWritingTask = "all";
    function questionTypeCatalog() {
      const catalog = new Map();
      const sourceGroups = {
        cam: BOOK_GROUPS.find(g => g.key === "cam").ids,
        vol: BOOK_GROUPS.find(g => g.key === "vol").ids,
        recent: BOOK_GROUPS.find(g => g.key === "recent").ids
      };
      for (const b of books) {
        const source = Object.keys(sourceGroups).find(key => sourceGroups[key].includes(b.id));
        if (typeSource !== "all" && source !== typeSource) continue;
        if (!typeSkill) continue;
        if (typeSkill === "writing") {
          for (const t of b.tests) {
            if (!t.writing) continue;
            for (const [taskIndex, w] of t.writing.entries()) {
              if (typeWritingTask !== "all" && String(w.task) !== String(typeWritingTask)) continue;
              const category = w.type || (w.task === 1 ? "Task 1: Report" : "Task 2: Essay");
              const labels = [category, `Task ${w.task}`];
                            const heading = t.brief || (w.task === 1 ? `Writing Task 1` : `Writing Task 2`);
              if (!catalog.has(category)) catalog.set(category, []);
              catalog.get(category).push({
                book: b, test: t, skill: "writing", index: taskIndex,
                task: w.task, w, labels, questions: [w.task], heading,
                brief: t.brief, date: w.date
              });
            }
          }
          continue;
        }
        for (const t of b.tests) for (const skill of [typeSkill]) {
          const sections = skill === "listening" ? t.listening?.parts : t.reading?.passages;
          for (const [index, sec] of (sections || []).entries()) {
            for (const [groupIndex, group] of (sec.groups || []).entries()) {
              const labels = questionTypeLabelsForGroup(group, b, t, skill, index + 1, groupIndex);
              const categories = labels.length ? [...new Set(labels)] : ["Needs type review"];
              const questions = [...new Set(groupQs(group))];
              const heading = group.heading || group.html?.match(/<h[1-6][^>]*>(.*?)<\/h[1-6]>/i)?.[1]?.replace(/<[^>]+>/g, "").trim();
              for (const category of categories) {
                if (!catalog.has(category)) catalog.set(category, []);
                catalog.get(category).push({ book: b, test: t, skill, index, sec, group, groupIndex, labels, questions, heading });
              }
            }
          }
        }
      }
      const bookOrder = new Map(BOOK_GROUPS.flatMap((g, gi) => g.ids.map((id, bi) => [id, [gi, bi]])));
      return [...catalog.entries()].sort((a, b) => a[0].localeCompare(b[0])).map(([name, items]) => ({
        name,
        items: items.sort((a, b) => {
          const aa = bookOrder.get(a.book.id) || [99, 99], bb = bookOrder.get(b.book.id) || [99, 99];
          return aa[0] - bb[0] || aa[1] - bb[1] || a.test.n - b.test.n || ["listening", "reading", "writing"].indexOf(a.skill) - ["listening", "reading", "writing"].indexOf(b.skill) || a.index - b.index;
        })
      }));
    }
    function drawQuestionTypeBrowser() {
      const catalog = questionTypeCatalog();
      const sourceSelect = `<label class="qtype-source">Nguồn đề
        <select data-qtype-source>
          <option value="all"${typeSource === "all" ? " selected" : ""}>Tất cả</option>
          <option value="cam"${typeSource === "cam" ? " selected" : ""}>Cambridge</option>
          <option value="vol"${typeSource === "vol" ? " selected" : ""}>VOL</option>
          <option value="recent"${typeSource === "recent" ? " selected" : ""}>Recent Tests</option>
        </select>
      </label>`;
      const selected = catalog.find(item => item.name === selectedType);
      
      let writingFilterHtml = "";
      if (typeSkill === "writing") {
        writingFilterHtml = `<div class="writing-task-selector" style="display:flex;gap:8px;margin:12px 0 16px;flex-wrap:wrap">
          <button class="pill${typeWritingTask === "all" ? " on" : ""}" data-wtask="all">Tất cả Task</button>
          <button class="pill${typeWritingTask === "1" ? " on" : ""}" data-wtask="1">📊 Task 1 (Báo cáo số liệu & Bản đồ)</button>
          <button class="pill${typeWritingTask === "2" ? " on" : ""}" data-wtask="2">✍️ Task 2 (Nghị luận xã hội / Essay)</button>
        </div>`;
      }
      
      body.innerHTML = `<div class="qtype-browser">
        ${sourceSelect}
        <div class="qtype-skills" aria-label="Chọn kỹ năng">
          <button class="qtype-skill${typeSkill === "listening" ? " on" : ""}" data-qskill="listening">🎧 Listening</button>
          <button class="qtype-skill${typeSkill === "reading" ? " on" : ""}" data-qskill="reading">📖 Reading</button>
          <button class="qtype-skill${typeSkill === "writing" ? " on" : ""}" data-qskill="writing">✍️ Writing</button>
        </div>
        ${writingFilterHtml}
        <div class="qtype-grid">${catalog.map(item => `<button class="qtype-card${item.name === selectedType ? " on" : ""}" data-qtype="${esc(item.name)}"><b>${esc(item.name)}</b><span class="qtype-count">${item.items.length}</span></button>`).join("")}</div>
        ${selected ? `<div class="qtype-results-head"><button class="qtype-back" data-qtype-back>← Tất cả dạng</button><h3>${esc(selected.name)} · ${selected.items.length} bài</h3></div>
          <div class="qtype-results">${selected.items.map(item => {
            const isW = item.skill === "writing";
            const partName = isW ? `Task ${item.task}` : item.skill === "listening" ? `Part ${item.index + 1}` : `Passage ${item.index + 1}`;
            const title = item.heading || (isW ? `Writing Task ${item.task}` : item.sec.title || `${partName} ${item.test.n}`);
            const href = isW ? `#/${item.book.id}/${item.test.n}/writing` : `#/${item.book.id}/${item.test.n}/${item.skill}/p${item.index + 1}/g${item.groupIndex + 1}`;
            const sub = isW ? `${esc(bookFull(item.book.id))} · ${esc(testName(item.test))} · Task ${item.task}` : `${esc(bookFull(item.book.id))} · ${esc(testName(item.test))} · ${SKILL_NAMES[item.skill]} · ${partName}`;
            return `<a class="qtype-result" href="${href}"><small>${sub}</small><b>${esc(title)}</b>${isW ? "" : availabilityWarning(item.test, item.skill, item.sec)}<span class="qtype-result-types">${item.labels.map(label => `<i>${esc(label)}</i>`).join("")}</span></a>`;
          }).join("")}</div>` : ""}
      </div>`;
      body.querySelector("[data-qtype-source]").onchange = e => { typeSource = e.target.value; drawQuestionTypeBrowser(); };
      body.querySelectorAll("[data-qskill]").forEach(button => button.onclick = () => {
        typeSkill = button.dataset.qskill;
        selectedType = null;
        drawQuestionTypeBrowser();
      });
      body.querySelectorAll("[data-wtask]").forEach(button => button.onclick = () => {
        typeWritingTask = button.dataset.wtask;
        selectedType = null;
        drawQuestionTypeBrowser();
      });
      body.querySelectorAll("[data-qtype]").forEach(button => button.onclick = () => {
        selectedType = selectedType === button.dataset.qtype ? null : button.dataset.qtype;
        drawQuestionTypeBrowser();
      });
      body.querySelector("[data-qtype-back]")?.addEventListener("click", () => { selectedType = null; drawQuestionTypeBrowser(); });
    }
    function drawLibrary() {
      groupsEl.replaceChildren();
      for (const g of BOOK_GROUPS) {
        const hasAny = g.ids.some(id => books.some(x => x.id === id));
        const gbtn = h(`<button class="grp-tab${!typeMode && g.key === curGrp.key ? " on" : ""}"${hasAny ? "" : " disabled"}>${g.label}</button>`);
        if (hasAny) gbtn.onclick = () => {
          typeMode = false;
          selectedType = null;
          typeSkill = "reading";
          curGrp = g;
          const savedInGrp = store.get(`ielts:tab:${g.key}`, null);
          const nextId = (savedInGrp && books.some(x => x.id === savedInGrp)) ? savedInGrp : g.ids.find(id => books.some(x => x.id === id));
          if (nextId != null) { tab = nextId; store.set("ielts:tab", tab); store.set(`ielts:tab:${g.key}`, tab); }
          drawLibrary();
        };
        groupsEl.append(gbtn);
      }
      const typeBtn = h(`<button class="grp-tab${typeMode ? " on" : ""}">🧩 Dạng câu hỏi</button>`);
      typeBtn.onclick = () => { typeMode = true; selectedType = null; typeSkill = "reading"; drawLibrary(); };
      groupsEl.append(typeBtn);
      if (typeMode) {
        tabsEl.style.display = "none";
        drawQuestionTypeBrowser();
        return;
      }
      tabsEl.replaceChildren();
      if (curGrp.ids.length > 1) {
        tabsEl.style.display = "";
        for (const id of curGrp.ids) {
          const b = books.find(x => x.id === id);
          const btn = h(`<button class="tab2${id === tab ? " on" : ""}"${b ? "" : " disabled"}>${bookShort(id)}</button>`);
          if (b) btn.onclick = () => {
            tab = id;
            store.set("ielts:tab", id);
            store.set(`ielts:tab:${curGrp.key}`, id);
            tabsEl.querySelectorAll(".tab2").forEach(x => x.classList.toggle("on", x === btn));
            drawBook(b);
          };
          tabsEl.append(btn);
        }
      } else {
        tabsEl.style.display = "none";
      }
      const curB = books.find(b => b.id === tab);
      if (curB) drawBook(curB);
    }
    function drawBook(b) {
      body.replaceChildren();
      if (b.id === 102) {
        drawWritingBook(b);
        return;
      }
      const grid = h(`<div class="tiles"></div>`);
      b.tests.forEach((t, ti) => {
        const subText = t.linked ? `${bookFull(t.linked.book)} · Test ${t.linked.test} · ${t.linked.skill === "reading" ? "Passage" : "Part"} ${t.linked.part}` : b.id > 100 && t.reading ? t.reading.passages.map(p => p.title).join(" · ") : "";
        const sub = subText && subText !== t.name ? `<div class="tile-sub">${esc(subText)}</div>` : "";
        const tile = h(`<div class="tile v${ti % 4}"><div class="tile-top"><span class="tile-no">${t.name ? "★" : t.n}</span><div><div class="tile-title">${esc(testName(t))}</div>${sub}</div></div><div class="tile-skills"></div></div>`);
        const box = tile.querySelector(".tile-skills");
        for (const s of Object.keys(SKILL_NAMES)) {
          if (!t[s]) continue;
          const row = h(`<div class="srow"></div>`);
          const link = h(`<a class="sbtn ${s}" href="#/${b.id}/${t.n}/${s}">${ICON[s]} ${SKILL_NAMES[s]}</a>`);
          if (s === "listening" || s === "reading") link.onclick = (e) => { e.preventDefault(); choosePart(b, t, s); };
          row.append(link);
          if (s === "listening" || s === "reading") {
            const warning = availabilityWarning(t, s);
            if (warning) row.append(h(warning));
            const ps = partScores(b, t, s);
            const secs = s === "listening" ? t[s].parts : t[s].passages;
            const totalQ = secs.reduce((n, sec) => n + sectionQs(sec).length, 0);
            const doneParts = ps.filter(Boolean);
            const right = doneParts.reduce((n, x) => n + x.right, 0);
            const doneQ = doneParts.reduce((n, x) => n + x.total, 0);
            const acc = doneQ ? right / doneQ : 0;
            const color = !doneQ ? "#d6c7c8" : acc >= 0.8 ? "#2e9a52" : acc >= 0.5 ? "#f0b429" : "#ff5a3c";
            const deg = Math.round(right / totalQ * 360);
            const tip = secs.map((_, i) => `${s === "listening" ? "Part" : "Passage"} ${i + 1}: ${ps[i] ? ps[i].right + "/" + ps[i].total : "chưa làm"}`).join("\n");
            row.append(h(`<div class="ring${doneQ ? "" : " empty"}" title="${tip}" style="--c:${color};--deg:${deg}deg">
              <div class="ring-in">${doneQ ? `<b>${right}</b><small>/${totalQ}</small>` : "<small>chưa làm</small>"}</div></div>`));
            if (doneQ && doneParts.length < secs.length) row.append(h(`<span class="ring-note">${doneParts.length}/${secs.length} phần</span>`));
          }
          box.append(row);
        }
        grid.append(tile);
      });
      body.append(grid);
    }
    let wFilterTask = "all", wFilterType = "all", wSearchQuery = "";
    function drawWritingBook(b) {
      body.replaceChildren();

      const task1Types = ["Bar Chart", "Line Graph", "Pie Chart", "Table", "Map", "Process / Diagram", "Mixed / Multiple Charts"];
      const task2Types = ["Opinion / Agree or Disagree", "Discussion (Both Views)", "Problem & Solution", "Advantages & Disadvantages"];

      const countT1 = b.tests.filter(t => (t.writing || []).some(w => w.task === 1)).length;
      const countT2 = b.tests.filter(t => (t.writing || []).some(w => w.task === 2)).length;

      function getAvailableTypes() {
        if (wFilterTask === "1") return task1Types;
        if (wFilterTask === "2") return task2Types;
        return [...task1Types, ...task2Types];
      }

      const tb = h(`<div class="writing-lib-header">
        <div class="w-lib-intro">
          <div class="w-lib-title"><b>📝 IELTS Writing Library</b> <span class="w-lib-count">${b.tests.length} đề thi kèm bài mẫu phân tích</span></div>
          <div class="w-lib-desc">Tổng hợp đề thi thật Task 1 (báo cáo số liệu & bản đồ) và Task 2 (nghị luận xã hội) kèm bài mẫu band 8.5+, gạch chân từ khóa & cấu trúc ăn điểm.</div>
        </div>
        <div class="w-lib-toolbar">
          <div class="w-lib-tasks">
            <button class="pill${wFilterTask === "all" ? " on" : ""}" data-wtask="all">Tất cả (${b.tests.length})</button>
            <button class="pill${wFilterTask === "1" ? " on" : ""}" data-wtask="1">📊 Task 1 (${countT1})</button>
            <button class="pill${wFilterTask === "2" ? " on" : ""}" data-wtask="2">✍️ Task 2 (${countT2})</button>
          </div>
          <div class="w-lib-filters">
            <select class="w-select-type" title="Lọc theo dạng bài">
              <option value="all">Tất cả dạng bài</option>
              ${getAvailableTypes().map(typ => `<option value="${esc(typ)}"${wFilterType === typ ? " selected" : ""}>${esc(typ)}</option>`).join("")}
            </select>
            <input type="search" class="w-search-input" placeholder="🔍 Tìm theo từ khóa, chủ đề..." value="${esc(wSearchQuery)}">
            ${(wFilterTask !== "all" || wFilterType !== "all" || wSearchQuery) ? `<button class="pill btn-reset-all" title="Xóa tất cả bộ lọc">✕ Đặt lại</button>` : ""}
          </div>
        </div>
      </div>`);

      body.append(tb);

      const cardsContainer = h(`<div class="w-cards-grid"></div>`);
      body.append(cardsContainer);

      const selType = tb.querySelector(".w-select-type");
      const searchInp = tb.querySelector(".w-search-input");

      function updateTypeOptions() {
        const types = getAvailableTypes();
        if (wFilterType !== "all" && !types.includes(wFilterType)) {
          wFilterType = "all";
        }
        selType.innerHTML = `<option value="all">Tất cả dạng bài</option>` +
          types.map(typ => `<option value="${esc(typ)}"${wFilterType === typ ? " selected" : ""}>${esc(typ)}</option>`).join("");
      }

      function updateResetBtn() {
        let btn = tb.querySelector(".btn-reset-all");
        const hasFilter = wFilterTask !== "all" || wFilterType !== "all" || wSearchQuery;
        if (hasFilter && !btn) {
          btn = h(`<button class="pill btn-reset-all" title="Xóa tất cả bộ lọc">✕ Đặt lại</button>`);
          btn.onclick = resetFilters;
          tb.querySelector(".w-lib-filters").append(btn);
        } else if (!hasFilter && btn) {
          btn.remove();
        }
      }

      function resetFilters() {
        wFilterTask = "all";
        wFilterType = "all";
        wSearchQuery = "";
        updateTypeOptions();
        searchInp.value = "";
        tb.querySelectorAll("[data-wtask]").forEach(x => x.classList.toggle("on", x.dataset.wtask === "all"));
        updateResetBtn();
        renderCards();
      }

      const existingReset = tb.querySelector(".btn-reset-all");
      if (existingReset) existingReset.onclick = resetFilters;

      tb.querySelectorAll("[data-wtask]").forEach(btn => btn.onclick = () => {
        wFilterTask = btn.dataset.wtask;
        tb.querySelectorAll("[data-wtask]").forEach(x => x.classList.toggle("on", x === btn));
        updateTypeOptions();
        updateResetBtn();
        renderCards();
      });

      selType.onchange = () => {
        wFilterType = selType.value;
        updateResetBtn();
        renderCards();
      };

      searchInp.oninput = () => {
        wSearchQuery = searchInp.value.trim().toLowerCase();
        updateResetBtn();
        renderCards();
      };

      function renderCards() {
        cardsContainer.replaceChildren();
        const filtered = b.tests.filter(t => {
          const w = t.writing?.[0] || {};
          if (wFilterTask !== "all" && String(w.task) !== String(wFilterTask)) return false;
          if (wFilterType !== "all" && w.type !== wFilterType) return false;
          if (wSearchQuery) {
            const numStr = `test ${t.n} #${t.n}`;
            const haystack = `${numStr} ${t.title || ""} ${t.brief || ""} ${w.type || ""} ${w.prompt || ""} ${w.sample || ""}`.toLowerCase();
            if (!haystack.includes(wSearchQuery)) return false;
          }
          return true;
        });

        if (!filtered.length) {
          const empty = h(`<div class="w-empty-hint">
            <div style="font-size:16px;font-weight:600;margin-bottom:8px">Không tìm thấy bài viết nào phù hợp</div>
            <div style="font-size:13px;color:var(--muted);margin-bottom:14px">Bạn có thể thử chọn dạng bài khác hoặc bấm nút đặt lại.</div>
            <button class="pill on" style="cursor:pointer">🔄 Đặt lại bộ lọc</button>
          </div>`);
          empty.querySelector("button").onclick = resetFilters;
          cardsContainer.append(empty);
          return;
        }

        filtered.forEach(t => {
          const w = t.writing[0];
          const taskClass = w.task === 1 ? "task1" : "task2";
          const card = h(`<a class="w-card" href="#/${b.id}/${t.n}/writing">
            <div class="w-card-top">
              <span class="w-card-no">#${t.n}</span>
              <div class="w-card-badges">
                <span class="w-badge ${taskClass}">Task ${w.task}</span>
                <span class="w-badge type">${esc(w.type || "General")}</span>
              </div>
            </div>
            <div class="w-card-title">${esc(t.brief || `Writing Task ${w.task}`)}</div>
            <div class="w-card-bottom">
              <span class="w-card-meta">${w.minutes} phút · ${w.words}+ từ</span>
              <span class="w-card-btn">📖 Xem & Phân tích →</span>
            </div>
          </a>`);
          cardsContainer.append(card);
        });
      }

      renderCards();
    }
    const cur = books.find(b => b.id === tab);
    drawLibrary();

    // random practice: a Listening part or Reading passage she hasn't scored yet (falls back to any)
    wrap.querySelector('[data-a="random"]').onclick = () => {
      const pool = [], fresh = [];
      for (const b of books) for (const t of b.tests) for (const s of ["listening", "reading"]) {
        if (!t[s]) continue;
        partScores(b, t, s).forEach((x, i) => { const hsh = `#/${b.id}/${t.n}/${s}/p${i + 1}`; pool.push(hsh); if (!x) fresh.push(hsh); });
      }
      const list = fresh.length ? fresh : pool;
      location.hash = list[Math.floor(Math.random() * list.length)];
    };
    wrap.querySelector('a[href="#library"]')?.addEventListener("click", (e) => { e.preventDefault(); wrap.querySelector("#library").scrollIntoView({ behavior: "smooth" }); });
    app.replaceChildren(wrap);
  }

  // score per part: single-part practice if done, otherwise taken from the full-test check
  function partScores(b, t, sk) {
    const secs = sk === "listening" ? t.listening.parts : t.reading.passages;
    const base = `${b.id}:${t.n}:${sk}`;
    const history = new Map(store.get("ielts:history", []).map(x => [x.id, x]));
    const firstRecord = (id) => {
      const saved = store.get(`ielts:${id}`, null);
      if (!saved) return null;
      if (saved.firstScore != null || saved.firstMarks) return { score: saved.firstScore, marks: saved.firstMarks || null, explicit: true };
      const tries = Math.max(saved.tries || 0, history.get(id)?.tries || 0);
      if (saved.firstTryDone == null && tries <= 1 && saved.score != null) return { score: saved.score, marks: saved.marks || null, explicit: false };
      return null;
    };
    const full = firstRecord(base);
    return secs.map((s, i) => {
      const qs = [...new Set(sectionQs(s))];
      const one = firstRecord(`${base}:p${i + 1}`);
      // Blank answers are omitted from stored marks, but count as wrong on submission.
      const normalized = record => record?.marks ? Object.fromEntries(qs.map(q => [q, record.marks[q] === true])) : null;
      // Preserve the established preference for explicit first-attempt snapshots
      // over legacy scores, and for a separate part when both are explicit.
      const candidates = [one, full].filter(Boolean).sort((a, b) => Number(b.explicit) - Number(a.explicit));
      for (const record of candidates) {
        if (record === one && record.score != null) return { right: record.score, total: qs.length, marks: normalized(record) };
        if (record.marks && (record.score != null || qs.some(q => typeof record.marks[q] === "boolean"))) {
          return { right: qs.filter(q => record.marks[q] === true).length, total: qs.length, marks: normalized(record) };
        }
      }
      return null;
    });
  }

  // Only assign a question when its group has one unambiguous type. A scanned
  // answer grid can cover several types; section labels do not identify its ranges.
  function questionTypesByQuestion(sec, b, t, sk, part) {
    const key = `${b.id}:${t.n}:${sk}:${part}`;
    const categories = labels => [...new Set((labels || []).map(questionTypeCategory))];
    const sectionTypes = categories(QUESTION_TYPE_OVERRIDES[key]);
    const result = new Map();
    for (const [index, group] of sec.groups.entries()) {
      const override = QUESTION_TYPE_OVERRIDES[`${key}:${index + 1}`];
      let types;
      if (override) types = categories(override);
      else if (sectionTypes.length === 1) types = sectionTypes;
      else {
        // Use the same instruction parser as the library, without section overrides.
        types = categories(questionTypeLabels({ groups: [group] }, { id: 0 }, { n: 0 }, sk, 0));
        if (group.type === "multi") types = ["Multiple choice (select more than one)"];
        const choices = (group.choices || []).join(" ").toUpperCase();
        if (/TRUE/.test(choices) && /FALSE/.test(choices)) types = ["True / False / Not Given"];
        else if (/YES/.test(choices) && /NO/.test(choices)) types = ["Yes / No / Not Given"];
        if (types[0] === "Gap-fill completion" || types[0] === "Completion") types = [];
        if (types[0] === "Matching features") {
          const matching = sectionTypes.filter(x => x.startsWith("Matching"));
          const specific = MATCHING_LABEL_OVERRIDES[key];
          if (matching.length === 1) types = matching;
          else if (!sectionTypes.length && specific) types = [questionTypeCategory(specific)];
        }
        if (sectionTypes.length && types.some(x => !sectionTypes.includes(x))) types = [];
      }
      const type = types.length === 1 ? types[0] : null;
      for (const q of new Set(groupQs(group))) {
        const questionOverride = QUESTION_TYPE_OVERRIDES[`${key}:q${q}`];
        if (questionOverride) {
          const questionTypes = categories(Array.isArray(questionOverride) ? questionOverride : [questionOverride]);
          result.set(q, questionTypes.length === 1 ? questionTypes[0] : null);
          continue;
        }
        result.set(q, result.has(q) && result.get(q) !== type ? null : type);
      }
    }
    return result;
  }

  function collectQuestionTypeStats(items) {
    const stats = Object.fromEntries(["reading", "listening"].map(sk => [sk, { types: new Map(), classified: 0, missingMarks: 0, unmapped: 0 }]));
    for (const item of items) item.ps.forEach((score, index) => {
      if (!score) return;
      const stat = stats[item.skill];
      const mapping = questionTypesByQuestion(item.secs[index], item.book, item.test, item.skill, index + 1);
      const seen = new Set();
      for (const q of new Set(sectionQs(item.secs[index]))) {
        const mark = score.marks?.[q], type = mapping.get(q);
        if (typeof mark !== "boolean") { stat.missingMarks++; continue; }
        if (!type) { stat.unmapped++; continue; }
        if (!stat.types.has(type)) stat.types.set(type, { name: type, right: 0, total: 0, sections: 0 });
        const row = stat.types.get(type);
        row.right += Number(mark);
        row.total++;
        stat.classified++;
        if (!seen.has(type)) { row.sections++; seen.add(type); }
      }
    });
    return stats;
  }

  // ---------- first-attempt history & question-type analysis (#/scores) ----------
  function collectScoreData() {
    const histMap = {};
    for (const h of store.get("ielts:history", [])) histMap[h.id] = h;
    const items = [];
    const bySkill = {
      listening: { right: 0, total: 0, fullDone: 0, partsDone: 0 },
      reading:   { right: 0, total: 0, fullDone: 0, partsDone: 0 }
    };

    for (const b of books) for (const t of b.tests) for (const sk of ["listening", "reading"]) {
      if (!t[sk]) continue;
      const secs = sk === "listening" ? t[sk].parts : t[sk].passages;
      const ps = partScores(b, t, sk);
      const doneParts = ps.filter(Boolean);
      if (!doneParts.length) continue;

      const right = doneParts.reduce((n, x) => n + x.right, 0);
      const doneQ = doneParts.reduce((n, x) => n + x.total, 0);
      const totalQ = secs.reduce((n, sec) => n + sectionQs(sec).length, 0);
      const isFull = doneParts.length === secs.length;
      const eq40 = Math.round(right / doneQ * 40);
      const band = bandFor(sk, eq40);

      const skStat = bySkill[sk];
      skStat.right += right;
      skStat.total += doneQ;
      skStat.partsDone += doneParts.length;
      if (isFull) skStat.fullDone++;
      const fullKey = `${b.id}:${t.n}:${sk}`;
      const fullSaved = store.get(`ielts:${fullKey}`, null);
      let latestTs = histMap[fullKey]?.ts || fullSaved?.updatedAt || 0;
      let latestDate = histMap[fullKey]?.date || "";
      let tries = fullSaved?.tries || 0;
      secs.forEach((_, idx) => {
        const pk = `${fullKey}:p${idx + 1}`;
        const pSaved = store.get(`ielts:${pk}`, null);
        const hEntry = histMap[pk];
        if ((hEntry?.ts || 0) > latestTs) { latestTs = hEntry.ts; latestDate = hEntry.date; }
        if ((pSaved?.updatedAt || 0) > latestTs) latestTs = pSaved.updatedAt;
        if (!tries && pSaved?.tries) tries = Math.max(tries, pSaved.tries);
      });

      // Review links for Listening need an explicit mode so the router does
      // not mistake a history visit for a new attempt and show the mode picker.
      let reviewHref = `#/${b.id}/${t.n}/${sk}` + (sk === "listening" ? "/normal" : "");
      if (fullSaved?.revealed) reviewHref = `#/${b.id}/${t.n}/${sk}/result`;
      else if (doneParts.length === 1) {
        const pi = ps.findIndex(Boolean);
        const pSaved = store.get(`ielts:${b.id}:${t.n}:${sk}:p${pi + 1}`, null);
        reviewHref = `#/${b.id}/${t.n}/${sk}/p${pi + 1}` + (pSaved?.revealed ? "/result" : "");
      }

      items.push({
        book: b, test: t, skill: sk, ps, secs, right, doneQ, totalQ,
        acc: Math.round(right / doneQ * 100), eq40, band, isFull,
        doneCount: doneParts.length, totalParts: secs.length,
        ts: latestTs, date: latestDate, tries: tries || 1, reviewHref
      });
    }

    items.sort((a, b) => (b.ts - a.ts) || (b.book.id - a.book.id) || (a.test.n - b.test.n));

    for (const sk of ["listening", "reading"]) {
      const s = bySkill[sk];
      s.pct = s.total ? Math.round(s.right / s.total * 100) : null;
    }
    return { items, bySkill };
  }

  function renderScores(app) {
    document.title = "Lịch sử điểm · IELTS cho Mập";
    const { items, bySkill } = collectScoreData();
    const typeStats = collectQuestionTypeStats(items);
    const wrap = h(`<div class="home2 scores-page">
      <header class="topnav">
        <a class="brand" href="#/"><img src="assets/logo-cut.png" alt=""><span>IELTS cho Mập</span></a>
        <nav><a href="#/">🏠 Trang chủ</a><a href="#/scores" class="on">📊 Lịch sử điểm</a><a href="#/errors">📒 Sổ lỗi sai</a></nav>
      </header>
      <section class="score-heading">
        <h1>Lịch sử điểm</h1>
        <p>Chỉ tính điểm lần đầu. Mỗi câu được tính một lần; luyện lại không thay đổi thống kê.</p>
      </section>
      <section class="score-summary" aria-label="Độ chính xác lần đầu">
        ${["reading", "listening"].map(sk => {
          const stat = bySkill[sk];
          return `<div class="score-summary-card"><h2>${sk === "reading" ? "📖 Reading" : "🎧 Listening"}</h2>
            <strong>${stat.pct == null ? "–" : stat.pct + "%"}</strong>
            <span>${stat.total ? `${stat.right}/${stat.total} câu đúng · ${stat.partsDone} ${sk === "reading" ? "bài đọc" : "phần nghe"}` : "Chưa có điểm lần đầu"}</span></div>`;
        }).join("")}
      </section>
      <section class="book type-analysis">
        <div class="lib-head"><h2>Theo dạng câu hỏi</h2>
          <div class="tabs2 type-filters" aria-label="Kỹ năng">
            <button class="tab2 on" data-skill="reading" aria-pressed="true">📖 Reading</button>
            <button class="tab2" data-skill="listening" aria-pressed="false">🎧 Listening</button>
          </div>
        </div>
        <p class="score-note">Xếp từ tỉ lệ đúng thấp đến cao. Số câu đã làm giúp đánh giá mức độ chắc chắn của kết quả.</p>
        <div class="type-score-content"></div>
      </section>
      <section class="book">
        <div class="lib-head">
          <h2>Bài đã làm (${items.length})</h2>
          <div class="tabs2 score-filters">
            <button class="tab2 on" data-f="all">Tất cả</button>
            <button class="tab2" data-f="listening">🎧 Listening</button>
            <button class="tab2" data-f="reading">📖 Reading</button>
            <button class="tab2" data-f="full">Full test</button>
            <button class="tab2" data-f="partial">Từng phần</button>
          </div>
        </div>
        <div class="score-list"></div>
      </section>
    </div>`);

    function drawTypes(skill) {
      const stat = typeStats[skill];
      const rows = [...stat.types.values()].sort((a, b) => a.right / a.total - b.right / b.total || b.total - a.total || a.name.localeCompare(b.name));
      const total = bySkill[skill].total;
      wrap.querySelector(".type-score-content").innerHTML = `
        ${rows.length ? `<div class="type-table-wrap"><table class="type-score-table">
          <thead><tr><th scope="col">Dạng câu hỏi</th><th scope="col">Đúng / đã làm</th><th scope="col">Tỉ lệ đúng</th></tr></thead>
          <tbody>${rows.map(row => {
            const pct = Math.round(row.right / row.total * 100);
            return `<tr><th scope="row">${esc(row.name)}<small>${row.sections} ${skill === "reading" ? "bài đọc" : "phần nghe"}</small></th>
              <td>${row.right} / ${row.total}</td><td><div class="type-accuracy"><div class="type-meter" aria-hidden="true"><i style="width:${pct}%;background:${pct >= 80 ? "var(--fl-green)" : pct >= 60 ? "var(--fl-yellow)" : "var(--fl-coral)"}"></i></div><b>${pct}%</b></div></td></tr>`;
          }).join("")}</tbody></table></div>` : `<p class="score-empty">${total ? "Chưa đủ dữ liệu để phân tích theo dạng câu hỏi." : "Chưa có điểm lần đầu cho " + SKILL_NAMES[skill] + "."}</p>`}
        ${total ? `<p class="type-coverage">Đã phân tích ${stat.classified}/${total} câu.${stat.unmapped ? ` ${stat.unmapped} câu chưa có phân loại đến từng câu.` : ""}${stat.missingMarks ? ` ${stat.missingMarks} câu chỉ còn điểm tổng, thiếu kết quả từng câu của lần đầu.` : ""}</p>` : ""}`;
      wrap.querySelectorAll(".type-filters button").forEach(btn => {
        btn.classList.toggle("on", btn.dataset.skill === skill);
        btn.setAttribute("aria-pressed", String(btn.dataset.skill === skill));
      });
    }
    wrap.querySelectorAll(".type-filters button").forEach(btn => btn.onclick = () => drawTypes(btn.dataset.skill));
    drawTypes("reading");

    const listEl = wrap.querySelector(".score-list");
    let filter = "all";
    function drawList() {
      listEl.replaceChildren();
      const shown = items.filter(it => {
        if (filter === "listening") return it.skill === "listening";
        if (filter === "reading") return it.skill === "reading";
        if (filter === "full") return it.isFull;
        if (filter === "partial") return !it.isFull;
        return true;
      });
      if (!shown.length) {
        listEl.innerHTML = `<div class="soon">Chưa có bài làm trong mục này. <a href="#/">Chọn đề →</a></div>`;
        return;
      }
      for (const it of shown) {
        const pLabel = it.skill === "listening" ? "Part " : "Passage ";
        const chips = it.ps.map((p, i) => p
          ? `<a class="sc-part done" href="#/${it.book.id}/${it.test.n}/${it.skill}/p${i + 1}">${pLabel}${i + 1}: <b>${p.right}/${p.total}</b></a>`
          : ""
        ).join("");
        const badgeCls = it.band >= 7 ? "good" : it.band >= 5.5 ? "mid" : "low";
        let dateLabel = "Đã lưu";
        if (it.ts) {
          const d = new Date(it.ts);
          const timeStr = String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0");
          const dayStr = String(d.getDate()).padStart(2, "0") + "/" + String(d.getMonth() + 1).padStart(2, "0") + "/" + d.getFullYear();
          const isToday = it.date === today() || dateKey(d) === today();
          dateLabel = `${timeStr} · ${isToday ? "Hôm nay" : dayStr}`;
        } else if (it.date) {
          dateLabel = it.date === today() ? "Hôm nay" : it.date.split("-").reverse().join("/");
        }
        let scopeBadge = "";
        if (it.isFull) {
          scopeBadge = `<span class="sc-scope full">${it.totalParts}/${it.totalParts} phần</span>`;
        } else if (it.doneCount === 1) {
          const singleIdx = it.ps.findIndex(Boolean);
          const singleLabel = it.skill === "listening" ? `Part ${singleIdx + 1}` : `Passage ${singleIdx + 1}`;
          scopeBadge = `<span class="sc-scope single">${singleLabel}</span>`;
        } else {
          scopeBadge = `<span class="sc-scope partial">${it.doneCount}/${it.totalParts} phần</span>`;
        }

        const row = h(`<div class="sc-row ${it.isFull ? "row-full" : "row-part"}">
          <div class="sc-main">
            <div class="sc-title">
              <span class="sc-sk ${it.skill}">${it.skill === "listening" ? "🎧 Listening" : "📖 Reading"}</span>
              <b>${esc(bookFull(it.book.id))} · ${esc(testName(it.test))}</b>
              ${scopeBadge}
              <span class="sc-date">${dateLabel}</span>
            </div>
            <div class="sc-parts">${chips}</div>
          </div>
          <div class="sc-right">
            <div class="sc-score"><b>${it.right}</b><small>/${it.doneQ}</small> <span>(lần đầu · ${it.acc}%)</span></div>
            ${it.isFull && it.totalQ === 40 ? `<div class="sc-band ${badgeCls}">Band ${it.band.toFixed(1)}</div>` : ""}
            <div class="sc-actions">
              <a class="m-btn" href="${it.reviewHref}">${it.isFull ? "Xem bài" : "Làm tiếp"} →</a>
            </div>
          </div>
        </div>`);
        listEl.append(row);
      }
    }
    wrap.querySelectorAll(".score-filters .tab2").forEach(btn => btn.onclick = () => {
      filter = btn.dataset.f;
      wrap.querySelectorAll(".score-filters .tab2").forEach(x => x.classList.toggle("on", x === btn));
      drawList();
    });
    drawList();
    app.replaceChildren(wrap);
  }

  // ---------- error log page ----------
  function mdLite(s) {
    return esc(s).replace(/^### (.*)$/gm, "<h4>$1</h4>").replace(/^## (.*)$/gm, "<h3>$1</h3>").replace(/^# (.*)$/gm, "<h3>$1</h3>")
      .replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/^\s*[-*] (.*)$/gm, "<li>$1</li>").replace(/\n{2,}/g, "<br><br>").replace(/\n/g, "<br>");
  }
  function aiPrompt(entries) {
    const data = entries.map(e => ({
      book: bookFull(e.book), test: e.test, skill: e.skill, part: e.part, question: e.q, context: e.question,
      first_wrong_answer: e.firstWrongAnswer, final_answer: e.yourAnswer, correct: e.correct,
      still_wrong: e.stillWrong, error_type: e.type || null, student_note: e.note || null
    }));
    return `Bạn là giáo viên IELTS. Dưới đây là sổ lỗi sai của một học viên (dạng JSON) khi làm đề Cambridge IELTS. ` +
      `Mỗi mục là một câu học viên làm sai (hoặc sai lần đầu rồi tự sửa), kèm loại lỗi và ghi chú tự giải thích của học viên nếu có.\n\n` +
      `Hãy phân tích bằng tiếng Việt:\n1. Các điểm yếu chính (xếp theo mức độ thường gặp), mỗi điểm kèm ví dụ cụ thể từ dữ liệu.\n` +
      `2. Dạng câu hỏi / dạng bẫy học viên hay mắc (vd: điền số, chính tả, paraphrase, distractor, map labelling...).\n` +
      `3. Kế hoạch luyện tập 2 tuần cụ thể, thực tế.\n4. 3 mẹo nhanh áp dụng ngay khi làm bài.\n` +
      `Viết ngắn gọn, thân thiện, dùng tiêu đề và gạch đầu dòng.\n\nDữ liệu:\n` + JSON.stringify(data, null, 1);
  }
  function renderErrors(app) {
    document.title = "Sổ lỗi sai · IELTS cho Mập";
    const all = Object.values(errlog.get()).sort((a, b) => (b.updated || b.created) - (a.updated || a.created));
    const byType = {};
    all.forEach(e => { const k = e.type || "Chưa phân loại"; byType[k] = (byType[k] || 0) + 1; });
    const wrap = h(`<div class="home2 errlog">
      <header class="topnav">
        <a class="brand" href="#/"><img src="assets/logo-cut.png" alt=""><span>IELTS cho Mập</span></a>
        <nav><a href="#/">🏠 Trang chủ</a><a href="#/scores">📊 Lịch sử điểm</a><a href="#/errors" class="on">📒 Sổ lỗi sai</a></nav>
      </header>
      <section class="hero2 slim"><div><div class="hello">📒 Sổ lỗi sai</div><h1>${all.length} câu đã sai</h1>
        <p class="cheer">Ghi lại vì sao sai — rồi để AI tìm điểm yếu giúp Mập nhé.</p></div></section>
      <section class="book ai-box">
        <h2>🤖 Phân tích điểm yếu bằng AI</h2>
        <div class="type-chips">${Object.entries(byType).sort((a, b) => b[1] - a[1]).map(([k, n]) => `<span>${esc(k)} <b>${n}</b></span>`).join("") || '<span class="muted">Chưa có lỗi nào — làm bài rồi bấm “Xem đáp án” nhé.</span>'}</div>
        <div class="ai-actions">
          <button class="btnx primary" data-a="ai">Phân tích bằng Claude</button>
          <button class="btnx" data-a="copy">Copy prompt (dán vào claude.ai)</button>
          <button class="btnx" data-a="json">Tải file JSON</button>
          <button class="btnx" data-a="key">🔑 API key</button>
        </div>
        <div class="ai-out">${store.get("ielts:ai-last", "") ? mdLite(store.get("ielts:ai-last", "")) : ""}</div>
      </section>
      <section class="book"><h2>Danh sách lỗi</h2><div class="err-list"></div></section>
    </div>`);
    const list = wrap.querySelector(".err-list");
    if (!all.length) list.innerHTML = `<div class="soon">Chưa có lỗi nào.</div>`;
    for (const e of all) {
      const row = h(`<div class="err-row">
        <div class="err-head"><b>${bookShort(e.book)} T${e.test} · ${SKILL_NAMES[e.skill]} ${e.skill === "listening" ? "Part" : "Passage"} ${e.part} · Q${e.q}</b>
          ${e.stillWrong ? '<span class="tag bad">sai</span>' : '<span class="tag ok">đã sửa</span>'}
          <button class="err-del" title="Xoá">✕</button></div>
        <div class="err-ctx">${esc(e.question || "")}</div>
        <div class="err-ans">${e.firstWrongAnswer ? `Lần đầu: <s>${esc(e.firstWrongAnswer)}</s> · ` : ""}${e.yourAnswer && e.stillWrong ? `Cuối: <s>${esc(e.yourAnswer)}</s> · ` : ""}Đáp án: <b>${esc(e.correct || "")}</b></div>
        <div class="rq-note"><select data-f="type"><option value="">Loại lỗi…</option>${ERROR_TYPES.map(x => `<option${e.type === x ? " selected" : ""}>${x}</option>`).join("")}</select>
          <textarea data-f="note" rows="2" placeholder="Vì sao sai?">${esc(e.note || "")}</textarea></div>
      </div>`);
      row.querySelectorAll("[data-f]").forEach(x => { const f = () => errlog.put({ id: e.id, [x.dataset.f]: x.value.trim(), updated: Date.now() }); x.oninput = f; x.onchange = f; });
      row.querySelector(".err-del").onclick = () => { if (confirm("Xoá lỗi này khỏi sổ?")) { errlog.del(e.id); row.remove(); } };
      list.append(row);
    }
    const out = wrap.querySelector(".ai-out");
    const current = () => Object.values(errlog.get());
    wrap.querySelector('[data-a="copy"]').onclick = async () => {
      try { await navigator.clipboard.writeText(aiPrompt(current())); alert("Đã copy! Mở claude.ai và dán vào là được."); }
      catch { prompt("Copy đoạn này:", aiPrompt(current())); }
    };
    wrap.querySelector('[data-a="json"]').onclick = () => {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([JSON.stringify(current(), null, 2)], { type: "application/json" }));
      a.download = "ielts-loi-sai.json"; a.click();
    };
    const askKey = () => {
      const k = prompt("Dán Anthropic API key (lưu trong trình duyệt này, không gửi đi đâu khác ngoài api.anthropic.com):", store.get("ielts:apikey", ""));
      if (k != null) store.set("ielts:apikey", k.trim());
      return store.get("ielts:apikey", "");
    };
    wrap.querySelector('[data-a="key"]').onclick = askKey;
    wrap.querySelector('[data-a="ai"]').onclick = async (ev) => {
      const entries = current();
      if (!entries.length) return alert("Chưa có lỗi nào để phân tích.");
      const key = store.get("ielts:apikey", "") || askKey();
      if (!key) return;
      const btn = ev.currentTarget; btn.disabled = true; btn.textContent = "Đang phân tích…";
      out.innerHTML = '<div class="muted">Claude đang đọc sổ lỗi…</div>';
      try {
        const { default: Anthropic } = await import("https://cdn.jsdelivr.net/npm/@anthropic-ai/sdk/+esm");
        const client = new Anthropic({ apiKey: key, dangerouslyAllowBrowser: true });
        const stream = client.beta.messages.stream({
          model: "claude-opus-5-5",
          max_tokens: 16000,
          output_config: { effort: "medium" },
          betas: ["server-side-fallback-2026-07-01"],
          fallbacks: "default",
          messages: [{ role: "user", content: aiPrompt(entries) }]
        });
        let text = "";
        stream.on("text", (d) => { text += d; out.innerHTML = mdLite(text); });
        const msg = await stream.finalMessage();
        if (msg.stop_reason === "refusal") throw new Error("Claude từ chối yêu cầu này.");
        text = msg.content.filter(b => b.type === "text").map(b => b.text).join("");
        out.innerHTML = mdLite(text);
        store.set("ielts:ai-last", text);
      } catch (err) {
        out.innerHTML = `<div class="bad-msg">Lỗi: ${esc(err.message || err)}${err.status === 401 ? " — API key sai, bấm 🔑 để nhập lại." : ""}</div>`;
      } finally { btn.disabled = false; btn.textContent = "Phân tích bằng Claude"; }
    };
    app.replaceChildren(wrap);
  }

  // Listening/Reading: pick the full test or a single part/passage
  function choosePart(b, t, sk) {
    const secs = sk === "listening" ? t.listening.parts : t.reading.passages;
    const label = sk === "listening" ? "Part" : "Passage";
    const base = `#/${b.id}/${t.n}/${sk}`;
    const scoreOf = (k, total) => {
      const s = store.get(k, null);
      const score = s?.firstScore ?? (s?.firstTryDone == null && (s?.tries || 0) <= 1 ? s?.score : null);
      return score != null ? `<span class="pick-score">${score}/${total} · first try</span>` : "";
    };
    const m = h(`<div class="modal"><div class="modal-card pick">
      <div class="pick-title">${esc(b.title)} · ${esc(testName(t))}<br><b>${SKILL_NAMES[sk]}</b></div>
      <a class="pick-full" href="${base}">📝 Làm full test <small>(${label} 1–${secs.length} · 40 câu)</small>${availabilityWarning(t, sk)}${scoreOf(`ielts:${b.id}:${t.n}:${sk}`, 40)}</a>
      <div class="pick-sub">hoặc luyện từng phần</div>
      <div class="pick-grid">${secs.map((s, i) => {
        const n = sectionQs(s).length;
        const types = questionTypeLabels(s, b, t, sk, i + 1);
        return `<a class="pick-part" href="${base}/p${i + 1}"><b>${label} ${i + 1}</b><small>${esc(s.title || "")}</small>${availabilityWarning(t, sk, s)}<span class="pick-types">${types.map(x => `<i>${esc(x)}</i>`).join("")}</span>${scoreOf(`ielts:${b.id}:${t.n}:${sk}:p${i + 1}`, n)}</a>`;
      }).join("")}</div>
      <button class="pick-close">Đóng</button>
    </div></div>`);
    m.onclick = (e) => { if (e.target === m || e.target.closest(".pick-close") || e.target.closest("a")) m.remove(); };
    document.body.append(m);
  }

  // ---------- shared top-bar pieces ----------
  function toastNotice(msg) {
    const old = document.querySelector(".time-toast");
    if (old) old.remove();
    const t = h(`<div class="time-toast">⏰ <b>Hết giờ làm bài!</b> <span>${esc(msg)}</span><button onclick="this.parentElement.remove()">✕</button></div>`);
    document.body.append(t);
    setTimeout(() => { if (t.parentElement) t.remove(); }, 8000);
  }

  function toolsHtml(extraRight, timerConfig) {
    const themes = [["default", "#fffaf8"], ["white", "#ffffff"], ["sepia", "#f5ecdf"], ["cream", "#fdf7e3"], ["mint", "#eaf4ec"], ["dark", "#24201f"]];
    const durOpts = [
      { v: 900, l: "15p" },
      { v: 1200, l: "20p" },
      { v: 1800, l: "30p" },
      { v: 3000, l: "50p" },
      { v: 3600, l: "1h" },
      { v: 0, l: "Đếm xuôi" }
    ];
    const curDur = timerConfig ? timerConfig.duration : 0;
    const durSelect = timerConfig ? `
      <select class="sel timer-sel" title="Thời gian làm bài" data-pref="timer-dur">
        ${durOpts.map(o => `<option value="${o.v}"${curDur === o.v ? " selected" : ""}>⏱️ ${o.l}</option>`).join("")}
      </select>` : "";

    return `<div class="tools">
      <span class="hide-sm">${themes.map(([k, c]) => `<button class="swatch${prefs.theme === k ? " on" : ""}" data-theme="${k}" title="${k}" style="background:${c}"></button>`).join(" ")}</span>
      <select class="sel" data-pref="font">
        ${[["Lexend", "Mặc định"], ["Merriweather", "Serif"], ["Nunito", "Nunito"]].map(([v, l]) => `<option value="${v}"${prefs.font === v ? " selected" : ""}>${l}</option>`).join("")}
      </select>
      <select class="sel" data-pref="size">
        ${[15, 16, 17, 18, 19, 20, 21, 23, 25].map(v => `<option value="${v}"${+prefs.size === v ? " selected" : ""}>${v}px</option>`).join("")}
      </select>
      <button class="ibtn hide-sm" data-act="full" title="Toàn màn hình">${icon.full}</button>
      ${durSelect}
      <span class="timer" title="Bấm để chọn lại thời gian">00:00</span>
      ${extraRight || ""}
    </div>`;
  }
  function wireTools(root, onTimerChange) {
    root.querySelectorAll(".swatch").forEach(s => s.onclick = () => {
      prefs.theme = s.dataset.theme; applyPrefs();
      root.querySelectorAll(".swatch").forEach(x => x.classList.toggle("on", x === s));
    });
    root.querySelectorAll("select[data-pref]:not(.timer-sel)").forEach(s => s.onchange = () => { prefs[s.dataset.pref] = s.value; applyPrefs(); });
    const full = root.querySelector('[data-act="full"]');
    if (full) full.onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
    const tSel = root.querySelector(".timer-sel");
    if (tSel && onTimerChange) {
      tSel.onchange = () => onTimerChange(+tSel.value);
    }
  }
  let timerId = null;
  function startTimer(el, key, countdown, onTimeUp) {
    clearInterval(timerId);
    const startAt = Date.now() - store.get(key, 0) * 1000;
    let notified = false;
    const tick = () => {
      const used = (Date.now() - startAt) / 1000;
      store.set(key, Math.floor(used));
      if (countdown > 0) {
        const left = countdown - used;
        if (left > 0) {
          el.textContent = fmt(left);
          el.classList.toggle("low", left < 300);
          el.classList.remove("overtime");
        } else {
          const over = Math.abs(left);
          el.textContent = "+" + fmt(over);
          el.classList.add("low", "overtime");
          if (!notified) {
            notified = true;
            toastNotice("Đã hết giờ làm bài rồi Mập ơi! Cứ tiếp tục làm xong rồi bấm Kiểm Tra nha 🌸");
            if (onTimeUp) onTimeUp();
          }
        }
      } else {
        el.textContent = fmt(used);
        el.classList.remove("low", "overtime");
      }
    };
    tick();
    timerId = setInterval(tick, 1000);
  }

  // ---------- listening / reading ----------
  function chooseListeningMode(app, book, test) {
    const base = `#/${book.id}/${test.n}/listening`;
    const wrap = h(`<div class="home2"><section class="book listening-mode-picker">
      <a class="m-btn" href="#/">← Trang chủ</a>
      <h1>${esc(bookFull(book.id))} · ${esc(testName(test))}</h1>
      <h2>Listening · Full test</h2>${availabilityWarning(test, "listening")}
      <div class="pick-grid">
        <a class="pick-part" href="${base}/normal"><b>Luyện thường · Normal</b><small>Chuyển Part sẽ chuyển audio đến đầu phần đó.</small></a>
        <a class="pick-part" href="${base}/exam"><b>Mô phỏng thi · Exam</b><small>Audio chạy theo thứ tự. Chuyển Part để xem câu hỏi không làm đổi audio.</small></a>
      </div>
    </section></div>`);
    app.replaceChildren(wrap);
    document.title = "Chọn chế độ Listening · IELTS cho Mập";
  }

  function nextAudioPart(sections, index) {
    const src = sections[index]?.audio;
    for (let i = index + 1; i < sections.length; i++) if (sections[i].audio !== src) return i;
    return -1;
  }

  function renderQuiz(app, book, test, skill, mode, mode2, mode3) {
    const data = test[skill];
    // single-part practice: #/13/1/listening/p2 (results at .../p2/result); otherwise the full test
    const only = /^p\d$/.test(mode || "") ? +mode.slice(1) - 1 : null;
    const requestedGroup = /^g\d+$/.test(mode2 || "") ? +mode2.slice(1) - 1 : null;
    const isResult = mode === "result" || mode2 === "result" || mode3 === "result";
    const allSections = skill === "listening" ? data.parts : data.passages;
    const sourceSection = only == null ? null : allSections[only];
    const focusGroup = requestedGroup != null && sourceSection?.groups?.[requestedGroup] ? requestedGroup : null;
    const group = focusGroup == null ? null : sourceSection.groups[focusGroup];
    const groupQsList = group ? groupQs(group) : [];
    const scopeLabel = group ? `Questions ${groupQsList[0]}–${groupQsList[groupQsList.length - 1]}` : "";
    const sections = only == null ? allSections : [group ? { ...sourceSection, groups: [group] } : sourceSection];
    const num = (i) => (only == null ? i + 1 : only + 1);
    const fullListening = skill === "listening" && only == null;
    const listeningMode = mode === "exam" ? "exam" : "normal";
    const basePath = `#/${book.id}/${test.n}/${skill}` + (only != null ? `/p${only + 1}${focusGroup != null ? `/g${focusGroup + 1}` : ""}` : fullListening ? `/${listeningMode}` : "");
    const key = `ielts:${book.id}:${test.n}:${skill}` + (only == null ? "" : `:p${only + 1}${focusGroup == null ? "" : `:g${focusGroup + 1}`}`);
    const saved = store.get(key, {});
    const historyId = key.slice("ielts:".length);
    const historyEntry = store.get("ielts:history", []).find(x => x.id === historyId);
    const legacyTries = Math.max(saved.tries || 0, historyEntry?.tries || 0);
    const legacyCompleted = saved.score != null || !!historyEntry;
    const legacyFirstKnown = legacyTries <= 1;
    const firstTryDone = saved.firstTryDone ?? (saved.firstScore != null || (legacyCompleted && legacyFirstKnown));
    const firstScore = Object.prototype.hasOwnProperty.call(saved, "firstScore")
      ? saved.firstScore
      : legacyFirstKnown ? (saved.score ?? historyEntry?.firstRight ?? historyEntry?.right ?? null) : null;
    const firstMarks = saved.firstMarks || (legacyFirstKnown ? saved.marks : null);
    // marks: {q: true|false} from the last "Kiểm Tra" (answers stay hidden); revealed: user chose "Xem đáp án"
    const st = { part: saved.part || 0, answers: saved.answers || {}, marks: saved.marks || {}, wrongEver: saved.wrongEver || {}, revealed: !!saved.revealed, tries: saved.tries || 0, score: saved.score, firstScore, firstMarks, firstTryDone, updatedAt: saved.updatedAt };
    const save = () => store.set(key, { part: st.part, answers: st.answers, marks: st.marks, wrongEver: st.wrongEver, revealed: st.revealed, tries: st.tries, score: st.score, firstScore: st.firstScore, firstMarks: st.firstMarks, firstTryDone: st.firstTryDone, checked: st.revealed, updatedAt: st.updatedAt });
    const locked = (q) => st.revealed || st.marks[q] === true;
    const allQs = sections.flatMap(sectionQs);
    const label = skill === "listening" ? "Part" : "Passage";
    document.title = `${bookShort(book.id)} ${testShort(test)} ${SKILL_NAMES[skill]}${only == null ? "" : ` ${label} ${only + 1}${scopeLabel ? ` · ${scopeLabel}` : ""}`} · IELTS cho Mập`;
    // band tables are for 40 questions; scale a single part up for an estimate
    store.set("ielts:last", { hash: basePath, label: `${bookShort(book.id)} · ${testName(test)} · ${SKILL_NAMES[skill]}${only == null ? "" : ` ${label} ${only + 1}${scopeLabel ? ` · ${scopeLabel}` : ""}`}` });
    const bandOf = (right) => bandFor(skill, Math.round(right * 40 / allQs.length));

    // Default timer: full reading = 60m (3600s), single reading = 20m (1200s), single listening = 15m (900s), full listening = count-up (0)
    const defaultCountdown = skill === "reading" ? (only == null ? 3600 : 1200) : (only != null ? 900 : 0);
    let chosenCountdown = store.get(`${key}:timerDur`, defaultCountdown);

    const shell = h(`<div class="shell">
      <div class="topbar">
        <div class="row">
          <a class="ibtn" href="#/" title="Quay lại">${icon.back}</a>
          <div class="parts"></div>
          ${toolsHtml('<button class="check">Kiểm Tra</button>', { duration: chosenCountdown })}
        </div>
        ${skill === "listening" ? `<div class="row">
          <button class="ibtn" data-act="mute" title="Tắt/mở tiếng">${icon.phones}</button>
          <button class="play" title="Phát">${icon.play}</button>
          <span class="time cur">00:00</span>
          <div class="seek"><i></i></div>
          <span class="time dur">00:00</span>
          <button class="ibtn" data-act="rate" title="Tốc độ">1x</button>
          ${fullListening ? `<span class="audio-mode">${listeningMode === "exam" ? "Mô phỏng thi" : "Luyện thường"} · <a href="#/${book.id}/${test.n}/listening">Đổi chế độ</a></span>` : ""}
          <span class="audio-status" aria-live="polite"></span>
          <audio preload="metadata"></audio>
        </div>` : ""}
      </div>
      <div class="sheet">
        <div class="sheet-head">
          <div><b class="ttl"></b> <span class="range"></span><div class="sub"></div><div class="part-mismatch"></div></div>
          <div class="src">${esc(book.title)} – ${esc(testName(test))}</div>
        </div>
        <div class="panes"></div>
      </div>
    </div>`);
    app.replaceChildren(shell);
    const timerEl = shell.querySelector(".timer");
    const launchTimer = (dur) => {
      startTimer(timerEl, key + ":time", dur);
    };
    wireTools(shell, (newDur) => {
      chosenCountdown = newDur;
      store.set(`${key}:timerDur`, newDur);
      // reset used time to 0 when user explicitly picks a new duration
      store.set(key + ":time", 0);
      launchTimer(newDur);
    });
    launchTimer(chosenCountdown);

    const partsEl = shell.querySelector(".parts");
    const panes = shell.querySelector(".panes");

    // ----- audio -----
    let audio = null, audioPart = -1, pendingAudioStart = null;
    const playAudio = () => audio.play().catch(() => {
      shell.querySelector(".audio-status").textContent = "Bấm Phát để tiếp tục audio.";
    });
    function loadPartAudio(index, navigation = false) {
      const sec = sections[index];
      const wasPlaying = !audio.paused;
      const oldPart = audioPart;
      audioPart = index;
      const status = shell.querySelector(".audio-status");
      const shared = sec.audio && sections.filter(x => x.audio === sec.audio).length > 1;
      status.textContent = sec.audio ? (shared ? "Audio toàn bộ đề" : `Audio Part ${num(index)}`) : `Part ${num(index)} chưa có audio`;
      if (!sec.audio) { audio.pause(); audio.removeAttribute("src"); audio.load(); return; }
      const src = new URL(encodeURI((book.audioDir || "") + sec.audio), document.baseURI).href;
      // a linked Focus part plays from its own offset even when it is the whole "test"
      const start = listeningMode === "exam" && fullListening && !test.linked ? 0 : (sec.audioStart || 0);
      if (audio.src !== src) {
        pendingAudioStart = start;
        audio.src = src;
        audio.load();
        if (wasPlaying) playAudio();
      } else if (navigation && oldPart !== index && (!shared || sec.audioStart != null)) {
        if (audio.readyState >= 1) audio.currentTime = start;
        else pendingAudioStart = start;
      }
    }
    if (skill === "listening") {
      audio = shell.querySelector("audio");
      const playBtn = shell.querySelector(".play"), cur = shell.querySelector(".cur"), dur = shell.querySelector(".dur");
      const seek = shell.querySelector(".seek"), bar = seek.querySelector("i");
      const rates = [0.75, 1, 1.25, 1.5];
      playBtn.onclick = () => audio.paused ? playAudio() : audio.pause();
      audio.onplay = () => playBtn.innerHTML = icon.pause;
      audio.onpause = () => playBtn.innerHTML = icon.play;
      audio.onloadstart = () => { cur.textContent = "00:00"; dur.textContent = "00:00"; bar.style.width = "0%"; };
      audio.onloadedmetadata = () => {
        dur.textContent = fmt(audio.duration);
        if (pendingAudioStart != null) { audio.currentTime = pendingAudioStart; pendingAudioStart = null; }
      };
      audio.onerror = () => { shell.querySelector(".audio-status").textContent = "Không tải được audio. Hãy thử tải lại trang."; };
      audio.ontimeupdate = () => { cur.textContent = fmt(audio.currentTime); bar.style.width = (audio.currentTime / audio.duration * 100 || 0) + "%"; };
      audio.onended = () => {
        const next = nextAudioPart(sections, audioPart);
        if (next < 0) return;
        if (fullListening && listeningMode === "exam") loadPartAudio(next);
        else showPart(next);
        if (sections[next].audio) playAudio();
      };
      seek.onclick = (e) => { const r = seek.getBoundingClientRect(); if (audio.duration) audio.currentTime = (e.clientX - r.left) / r.width * audio.duration; };
      const rateBtn = shell.querySelector('[data-act="rate"]');
      rateBtn.onclick = () => { const i = (rates.indexOf(audio.playbackRate) + 1) % rates.length; audio.playbackRate = rates[i]; rateBtn.textContent = rates[i] + "x"; };
      const muteBtn = shell.querySelector('[data-act="mute"]');
      muteBtn.onclick = () => { audio.muted = !audio.muted; muteBtn.innerHTML = audio.muted ? icon.mute : icon.phones; };
    }

    // ----- top bar chips -----
    function renderChips() {
      partsEl.replaceChildren();
      sections.forEach((sec, i) => {
        const chip = h(`<button class="chip${i === st.part ? " on" : ""}">${label.toUpperCase()} ${num(i)}</button>`);
        chip.onclick = () => showPart(i);
        partsEl.append(chip);
        if (i !== st.part) return;
        for (const q of sectionQs(sec)) {
          const b = h(`<button class="qn" data-qn="${q}">${q}</button>`);
          b.onclick = () => goTo(q);
          partsEl.append(b);
        }
      });
      paintNums();
    }
    function paintNums() {
      partsEl.querySelectorAll(".qn").forEach(b => {
        const q = +b.dataset.qn;
        b.classList.toggle("done", st.marks[q] == null && hasAnswer(q));
        b.classList.toggle("ok", st.marks[q] === true);
        b.classList.toggle("bad", st.marks[q] === false);
      });
    }
    function goTo(q) {
      const idx = sections.findIndex(s => sectionQs(s).includes(q));
      if (idx !== st.part) showPart(idx);
      const el = panes.querySelector(`[data-q="${q}"]`);
      if (el) { el.scrollIntoView({ behavior: "smooth", block: "center" }); el.focus?.({ preventScroll: true }); }
    }

    // ----- answers -----
    const hasAnswer = (q) => st.answers[q] != null && String(st.answers[q]).trim() !== "";
    const multiGroups = sections.flatMap(s => s.groups).filter(g => g.type === "multi");
    function isRight(q) {
      const mg = multiGroups.find(g => g.qs.includes(q));
      if (mg) {
        return multiAssign(mg)[q].right;
      }
      const pair = sections.flatMap(s => s.answerPairs || []).find(qs => qs.includes(q));
      if (pair) {
        // Paired blanks accept either order, but one repeated word earns only one mark.
        const prior = pair.slice(0, pair.indexOf(q));
        if (prior.some(other => hasAnswer(other) && norm(st.answers[other]) === norm(st.answers[q]))) return false;
      }
      return hasAnswer(q) && variants(data.answers[q]).includes(norm(st.answers[q]));
    }
    // "choose TWO, in either order": a pick that equals a question's key belongs to that question;
    // remaining (wrong) picks are handed to the unmatched questions in order.
    function multiAssign(g) {
      const picks = (st.answers["m" + g.qs[0]] || []).slice();
      const out = {}, left = [];
      const used = new Set();
      g.qs.forEach(q => {
        const k = norm(data.answers[q]);
        const hit = picks.find(p => norm(p) === k && !used.has(p));
        if (hit != null) { used.add(hit); out[q] = { right: true, pick: hit }; } else left.push(q);
      });
      const spare = picks.filter(p => !used.has(p));
      left.forEach((q, i) => { out[q] = { right: false, pick: spare[i] ?? "" }; });
      return out;
    }
    function setAnswer(q, v) {
      st.answers[q] = v; unmark(q); save(); paintNums();
    }
    // answer changed after a check -> drop its red mark until the next check
    function unmark(q) {
      if (st.marks[q] == null) return;
      delete st.marks[q];
      panes.querySelectorAll(`.gap[data-q="${q}"], .q[data-q="${q}"]`).forEach(el => {
        el.classList.remove("ok", "bad");
        el.querySelectorAll(".wrong").forEach(o => o.classList.remove("wrong"));
      });
    }

    // ----- group rendering -----
    function gapHtml(q, letters) {
      if (letters) {
        return `<span class="gap" data-q="${q}"><select data-q="${q}"><option value=""></option>${[...letters].map(l => `<option>${l}</option>`).join("")}</select></span>`;
      }
      return `<span class="gap" data-q="${q}"><input data-q="${q}" autocomplete="off" spellcheck="false"></span>`;
    }
    function boxHtml(g) {
      if (!g.box) return "";
      const isList = g.box.some(([, t]) => t.length > 28);
      return `<div class="box${isList ? " list" : ""}">${g.boxTitle ? `<div class="bt">${g.boxTitle}</div>` : ""}<div class="opts">${g.box.map(([k, t]) => `<div><span class="k">${k}</span>${t}</div>`).join("")}</div></div>`;
    }
    function renderGroup(g) {
      const qs = groupQs(g);
      const range = qs.length > 1 ? `Questions ${qs[0]}–${qs[qs.length - 1]}` : `Question ${qs[0]}`;
      const instr = g.instr.replace(/^Questions? [\d–-]+<br>/, "");
      const el = h(`<div class="group"><div class="group-head"><span class="title">${g.heading ? esc(g.heading) : range}</span></div><div class="group-body"><div class="instr">${g.heading ? range + "<br>" : ""}${instr}</div></div></div>`);
      const body = el.querySelector(".group-body");
      if (g.image) {
        const img = h(`<img class="fig" src="${g.image}" alt="" title="Bấm để phóng to">`);
        img.onclick = () => { const z = h(`<div class="fig-zoom"><img src="${g.image}" alt=""></div>`); z.onclick = () => z.remove(); document.body.append(z); };
        body.append(img);
      }

      if (g.type === "html") {
        body.insertAdjacentHTML("beforeend", boxHtml(g) + g.html.replace(/\[\[(\d+)\]\]/g, (_, q) => gapHtml(q, g.letters)));
      } else if (g.type === "mcq") {
        for (const it of g.items) {
          const q = h(`<div class="q" data-q="${it.q}" tabindex="-1"><div class="qt"><span class="num">${it.q}</span><div>${it.text}</div></div><div class="opts-list"></div></div>`);
          it.options.forEach((o, i) => q.querySelector(".opts-list").append(h(`<label class="opt" data-v="${LETTERS[i]}"><input type="radio" name="q${it.q}"><span class="L">${LETTERS[i]}</span><span>${o}</span></label>`)));
          body.append(q);
        }
      } else if (g.type === "choice") {
        for (const it of g.items) {
          const q = h(`<div class="q" data-q="${it.q}" tabindex="-1"><div class="qt"><span class="num">${it.q}</span><div>${it.text}</div></div><div class="pills">${g.choices.map(c => `<button class="pill" data-v="${c}">${c}</button>`).join("")}</div></div>`);
          body.append(q);
        }
      } else if (g.type === "match") {
        body.insertAdjacentHTML("beforeend", boxHtml(g));
        const letters = g.letters ? [...g.letters] : g.box.map(([k]) => k);
        for (const it of g.items) {
          body.append(h(`<div class="q match-row" data-q="${it.q}" tabindex="-1"><span class="num" style="flex:none;display:inline-grid;place-items:center;min-width:30px;height:30px;border-radius:8px;border:2px solid var(--frame);font-size:.7em;font-weight:700">${it.q}</span><span class="txt">${it.text}</span><span class="gap" data-q="${it.q}"><select data-q="${it.q}"><option value=""></option>${letters.map(l => `<option>${l}</option>`).join("")}</select></span></div>`));
        }
      } else if (g.type === "multi") {
        const q = h(`<div class="q" data-q="${g.qs[0]}" data-multi="${g.qs.join(",")}" tabindex="-1"><div class="qt"><span class="num">${g.qs.join("–")}</span><div>${g.text}</div></div><div class="opts-list"></div></div>`);
        g.options.forEach((o, i) => q.querySelector(".opts-list").append(h(`<label class="opt" data-v="${LETTERS[i]}"><input type="checkbox"><span class="L">${LETTERS[i]}</span><span>${o}</span></label>`)));
        body.append(q);
      }
      return el;
    }

    function bindInputs(root) {
      // text gaps + selects
      root.querySelectorAll("input[data-q], select[data-q]").forEach(inp => {
        const q = inp.dataset.q, gap = inp.closest(".gap");
        if (st.answers[q] != null) inp.value = st.answers[q];
        gap.classList.toggle("filled", !!inp.value);
        inp.addEventListener("input", () => { gap.classList.toggle("filled", !!inp.value); setAnswer(q, inp.value); });
        inp.addEventListener("change", () => { gap.classList.toggle("filled", !!inp.value); setAnswer(q, inp.value); });
        inp.disabled = locked(q);
      });
      // radio mcq + pills
      root.querySelectorAll(".q[data-q]:not([data-multi])").forEach(qel => {
        const q = qel.dataset.q;
        qel.querySelectorAll(".opt, .pill").forEach(o => {
          o.classList.toggle("sel", st.answers[q] === o.dataset.v);
          o.onclick = (e) => {
            e.preventDefault();
            if (locked(q)) return;
            st.answers[q] = st.answers[q] === o.dataset.v ? "" : o.dataset.v;
            qel.querySelectorAll(".opt, .pill").forEach(x => x.classList.toggle("sel", st.answers[q] === x.dataset.v));
            setAnswer(q, st.answers[q]);
          };
        });
      });
      // multi-select
      root.querySelectorAll(".q[data-multi]").forEach(qel => {
        const qs = qel.dataset.multi.split(",");
        const k = "m" + qs[0];
        const picks = () => st.answers[k] || [];
        const paint = () => qel.querySelectorAll(".opt").forEach(x => x.classList.toggle("sel", picks().includes(x.dataset.v)));
        paint();
        qel.querySelectorAll(".opt").forEach(o => o.onclick = (e) => {
          e.preventDefault();
          if (st.revealed || qs.every(q => st.marks[q] === true)) return;
          let p = picks().slice();
          if (p.includes(o.dataset.v)) p = p.filter(x => x !== o.dataset.v);
          else if (p.length < qs.length) p.push(o.dataset.v);
          st.answers[k] = p;
          qs.forEach((q, i) => { st.answers[q] = p[i] || ""; delete st.marks[q]; });
          qel.classList.remove("ok", "bad");
          save(); paint(); paintNums();
        });
      });
      markAll(root);
    }

    // Before reveal: only green/red from st.marks, never the key. After reveal: show keys too.
    function markAll(root) {
      const cls = (q) => st.marks[q] === true ? "ok" : st.marks[q] === false ? "bad" : null;
      root.querySelectorAll(".gap[data-q]").forEach(gap => {
        const q = +gap.dataset.q, c = cls(q);
        if (c) gap.classList.add(c);
        if (st.revealed && c !== "ok" && !gap.nextElementSibling?.classList.contains("key"))
          gap.insertAdjacentHTML("afterend", `<span class="key">→ ${esc(displayAns(data.answers[q]))}</span>`);
      });
      root.querySelectorAll(".q[data-q]").forEach(qel => {
        const multi = qel.dataset.multi;
        if (multi) {
          const qs = multi.split(",").map(Number), keys = qs.map(x => norm(data.answers[x]));
          if (qs.every(q => st.marks[q] != null)) qel.classList.add(qs.every(q => st.marks[q]) ? "ok" : "bad");
          qel.querySelectorAll(".opt").forEach(o => {
            const v = norm(o.dataset.v), picked = (st.answers["m" + qs[0]] || []).map(norm).includes(v);
            if (st.revealed && keys.includes(v)) o.classList.add("right");
            else if (picked && qs.some(q => st.marks[q] != null) && !keys.includes(v)) o.classList.add("wrong");
          });
          return;
        }
        const q = +qel.dataset.q, c = cls(q);
        if (c) qel.classList.add(c);
        if (qel.classList.contains("match-row")) return;
        const key = variants(data.answers[q]);
        qel.querySelectorAll(".opt, .pill").forEach(o => {
          if (st.revealed && key.includes(norm(o.dataset.v))) o.classList.add("right");
          else if (c === "bad" && st.answers[q] === o.dataset.v) o.classList.add("wrong");
          else if (c === "ok" && st.answers[q] === o.dataset.v) o.classList.add("right");
        });
      });
    }

    function paperHtml(sec) {
      return (sec.sourceNote || "") + `<div class="source-paper">${sec.sourcePages.map((p, i) => `<figure><button type="button" class="paper-open" data-paper="${i}" aria-label="Enlarge ${esc(p.alt)}"><img src="${p.src}" alt="${esc(p.alt)}" loading="lazy" decoding="async"></button><figcaption>Page ${i + 1} · Click to enlarge</figcaption></figure>`).join("")}</div>`;
    }
    function bindPaper(root, sec) {
      root.querySelectorAll("[data-paper]").forEach(b => b.onclick = () => {
        const p = sec.sourcePages[+b.dataset.paper];
        const dialog = h(`<dialog class="paper-zoom"><button type="button" class="paper-close">Close ×</button><img src="${p.src}" alt="${esc(p.alt)}"></dialog>`);
        dialog.querySelector("button").onclick = () => dialog.close();
        dialog.addEventListener("close", () => dialog.remove());
        document.body.append(dialog); dialog.showModal();
      });
    }
    function showPart(i) {
      st.part = i; save();
      const sec = sections[i], qs = sectionQs(sec);
      shell.querySelector(".ttl").textContent = `${label} ${num(i)}`;
      shell.querySelector(".range").textContent = `· Câu ${qs[0]}–${qs[qs.length - 1]}`;
      shell.querySelector(".sub").textContent = sec.title || "";
      shell.querySelector(".part-mismatch").innerHTML = mismatchWarning(test, skill, sec);
      const qPane = h(`<div class="pane"></div>`);
      sec.groups.forEach((g, groupIndex) => {
        const groupEl = renderGroup(g);
        groupEl.dataset.groupIndex = focusGroup == null ? groupIndex + 1 : focusGroup + 1;
        qPane.append(groupEl);
      });
      closeNotePop();
      if (sec.sourcePages) {
        const pPane = h(`<div class="pane passage paper-pane"></div>`);
        pPane.innerHTML = paperHtml(sec);
        bindPaper(pPane, sec);
        qPane.classList.add("paper-answers");
        panes.replaceChildren(pPane, qPane);
      } else if (skill === "reading") {
        const pPane = h(`<div class="pane passage"></div>`);
        pPane.innerHTML = sec.text;
        panes.replaceChildren(pPane, qPane);
        enableNotes(pPane, `${key}:notes:p${i}`);
        pPane.addEventListener("scroll", closeNotePop);
      } else {
        panes.replaceChildren(qPane);
      }
      if (skill === "listening") {
        if (audioPart < 0) loadPartAudio(fullListening && listeningMode === "exam" ? 0 : i);
        else if (!(fullListening && listeningMode === "exam") && audioPart !== i) loadPartAudio(i, true);
      }
      bindInputs(qPane);
      enableNotes(qPane, `${key}:notes:q${i}`);
      qPane.addEventListener("scroll", closeNotePop);
      renderChips();
      qPane.scrollTop = 0;
    }

    const resultHash = `${basePath}/result`;
    // Kiểm Tra: mark right/wrong only — keys stay hidden so the learner can try again.
    function check() {
      allQs.forEach(q => { if (hasAnswer(q)) st.marks[q] = isRight(q); else delete st.marks[q]; if (st.marks[q] === false && st.wrongEver[q] == null) { const mg = multiGroups.find(g => g.qs.includes(q)); st.wrongEver[q] = String(mg ? multiAssign(mg)[q].pick : st.answers[q]); } });
      st.score = allQs.filter(isRight).length;
      const firstAttempt = !st.firstTryDone;
      if (firstAttempt) {
        st.firstScore = st.score;
        st.firstMarks = { ...st.marks };
        st.firstTryDone = true;
      }
      st.tries++;
      st.updatedAt = Date.now();
      save();
      recordCompletion(book, test, skill, only, st.firstScore, allQs.length, st.tries, focusGroup);
      showPart(st.part);
      showCheckPopup(firstAttempt);
      if (firstAttempt && st.firstScore != null && st.firstScore / allQs.length >= 0.8) fireworks();
    }
    function reveal() {
      if (!confirm("Xem đáp án sẽ hiện toàn bộ đáp án đúng và transcript. Tiếp tục?")) return;
      allQs.forEach(q => { st.marks[q] = isRight(q); });
      st.score = allQs.filter(isRight).length;
      if (!st.firstTryDone) {
        st.firstScore = st.score;
        st.firstMarks = { ...st.marks };
        st.firstTryDone = true;
      }
      st.revealed = true;
      st.updatedAt = Date.now();
      save();
      recordCompletion(book, test, skill, only, st.firstScore, allQs.length, Math.max(1, st.tries), focusGroup);
      location.hash = resultHash;
    }
    function retry() {
      st.answers = {}; st.marks = {}; st.wrongEver = {}; st.revealed = false; st.score = null; st.part = 0; save();
      store.del(key + ":time");
      location.hash = basePath;
      route();
    }
    function showCheckPopup(firstAttempt = false) {
      document.querySelectorAll(".modal").forEach(m => m.remove());
      const right = allQs.filter(q => st.marks[q] === true).length;
      const blank = allQs.filter(q => !hasAnswer(q)).length;
      const wrong = allQs.length - right - blank;
      const done = right === allQs.length;
      const firstTryHighScore = firstAttempt && st.firstScore != null && st.firstScore / allQs.length >= 0.8;
      const m = h(`<div class="modal"><div class="modal-card">
        <img src="assets/logo-cut.png" alt="">
        <div class="big">${right}/${allQs.length}</div>
        <div class="band">${only == null ? `Band ước tính: <b>${bandOf(right).toFixed(1)}</b> · ` : `${label} ${only + 1} · `}lần thử ${st.tries}</div>
        <div class="mini-stats"><span class="c1">✓ ${right} đúng</span><span class="c3">✕ ${wrong} sai</span><span class="c2">– ${blank} bỏ trống</span></div>
        <p class="hint">${firstTryHighScore ? "🎆 Lần đầu đã đạt ít nhất 80% – Mập đỉnh quá! 🎆<br>" : ""}${done ? "Đúng hết rồi! Giỏi quá 🎀" : "Câu <b style='color:var(--bad)'>đỏ</b> là câu sai — sửa lại rồi bấm <b>Kiểm Tra</b> lần nữa nhé. Đáp án vẫn được giấu."}</p>
        <div class="btns">
          ${done ? "" : `<button class="primary" data-a="fix">Sửa câu sai</button>`}
          <button data-a="reveal"${done ? ' class="primary"' : ""}>Xem đáp án & transcript</button>
        </div>
      </div></div>`);
      m.onclick = (e) => {
        const a = e.target.dataset.a;
        if (e.target === m || a === "fix") {
          m.remove();
          const firstBad = allQs.find(q => st.marks[q] === false);
          if (firstBad) goTo(firstBad);
        }
        if (a === "reveal") { m.remove(); reveal(); }
      };
      document.body.append(m);
    }
    const checkBtn = shell.querySelector(".check");
    if (st.revealed) checkBtn.textContent = "Kết quả";
    checkBtn.onclick = () => {
      if (st.revealed) { location.hash = resultHash; return; }
      const blank = allQs.filter(q => !hasAnswer(q)).length;
      if (st.tries === 0 && blank && !confirm(`Còn ${blank} câu chưa làm. Vẫn kiểm tra?`)) return;
      check();
    };

    if (isResult && st.revealed) { clearInterval(timerId); return renderResults(); }
    showPart(Math.min(st.part, sections.length - 1));

    // ---------- results page ----------
    // the line of question text around question q (blank shown as ______)
    function contextFor(g, q) {
      if (g.type === "mcq" || g.type === "choice" || g.type === "match") {
        const it = g.items.find(x => x.q === q);
        return it ? it.text.replace(/<[^>]+>/g, "") : "";
      }
      if (g.type === "multi") return g.text.replace(/<[^>]+>/g, "");
      const tmp = document.createElement("div");
      tmp.innerHTML = g.html.replace(/<i>Example<\/i>\s*<br>/g, "").replace(/<br\s*\/?>/g, " ").replace(/\[\[(\d+)\]\]/g, (_, n) => `<span class="ctx-gap" data-n="${n}"></span>`);
      const gap = tmp.querySelector(`.ctx-gap[data-n="${q}"]`);
      if (!gap) return "";
      let el = gap.closest("li, td, p, .flow > div, h4") || gap.parentElement;
      // nested list item: only its own line
      const copy = el.cloneNode(true);
      copy.querySelectorAll("ul, ol").forEach(x => x.remove());
      copy.querySelectorAll(".ctx-gap").forEach(x => x.replaceWith(x.dataset.n == q ? " ______ " : " … "));
      let txt = copy.textContent.replace(/\s+/g, " ").trim();
      if (el.tagName === "TD") {
        const label = el.parentElement.firstElementChild;
        if (label && label !== el) txt = label.textContent.replace(/\s+/g, " ").trim().replace(/:$/, "") + ": " + txt;
      }
      return txt;
    }
    // "B" -> "B. option text" for letter answers
    function explainLetter(g, q, letter) {
      if (!letter) return "";
      const L = String(letter).trim().toUpperCase();
      if (g.type === "mcq") { const it = g.items.find(x => x.q === q); const i = LETTERS.indexOf(L); return it && it.options[i] ? `${L}. ${it.options[i]}` : letter; }
      if (g.type === "multi") { const i = LETTERS.indexOf(L); return g.options[i] ? `${L}. ${g.options[i]}` : letter; }
      if (g.box) { const b = g.box.find(([k]) => k.toUpperCase() === L || k === letter); return b ? `${b[0]}. ${b[1]}` : letter; }
      return letter;
    }

    function renderResults() {
      document.title = `Kết quả ${SKILL_NAMES[skill]}${only == null ? "" : ` · ${label} ${only + 1}${scopeLabel ? ` · ${scopeLabel}` : ""}`} · ${book.id > 100 ? "Real Test" : "C" + book.id} ${testShort(test)}`;
      const right = allQs.filter(isRight).length;
      const skipped = allQs.filter(q => !hasAnswer(q)).length;
      const wrong = allQs.length - right - skipped;
      const band = bandOf(right);
      const pct = n => (n / allQs.length * 100).toFixed(1) + "%";
      const msg = band >= 7 ? "Xuất sắc! Mập giỏi quá trời luôn 🎀"
        : band >= 5.5 ? "Làm tốt lắm! Cố thêm chút nữa là lên band rồi 💪"
        : "Không sao đâu, ai giỏi IELTS cũng từng \"lụm\" điểm như này";
      const hasScript = skill === "listening" && sections.some(s => s.script);
      const leftLabel = skill === "listening" ? ["Câu transcript", "Toàn bộ script"] : ["Bài đọc", null];

      const page = h(`<div class="results">
        <div class="res-top">
          <div class="res-nav">
            <a class="res-back" href="${basePath}">← Quay về bài làm</a>
            <div class="res-actions"><a class="res-btn" href="#/">Trang chủ</a><button class="res-btn" data-a="retry">Làm lại</button></div>
          </div>
          <div class="res-hero">
            <div><div class="res-kicker">Kết quả bài · ${esc(book.title)} – ${esc(testName(test))}</div><div class="res-title">${SKILL_NAMES[skill]}${only == null ? "" : ` · ${label} ${only + 1}${scopeLabel ? ` · ${scopeLabel}` : ""}`}</div></div>
            <div class="res-mascot"><div class="bubble">${msg}</div><img src="assets/logo-cut.png" alt=""></div>
          </div>
          <div class="res-stats${only == null ? "" : " three"}">
            <div class="stat"><span class="ic ok">✓</span><b>${right}</b><span>câu đúng</span><em class="c-ok">${pct(right)}</em></div>
            <div class="stat"><span class="ic skip">–</span><b>${skipped}</b><span>câu bỏ qua</span><em class="c-skip">${pct(skipped)}</em></div>
            <div class="stat"><span class="ic bad">✕</span><b>${wrong}</b><span>câu sai</span><em class="c-bad">${pct(wrong)}</em></div>
            ${only == null ? `<div class="stat"><span class="ic band">★</span><b>${band.toFixed(1)}</b><span>Band IELTS</span><em class="c-band">ước tính</em></div>` : ""}
          </div>
        </div>
        <div class="res-detail">
          <div class="res-tabbar"><span class="res-tab on">📖 Bài giải chi tiết</span></div>
          <div class="res-cols">
            <div class="res-left">
              <div class="res-subtabs">
                <button class="on" data-v="q">${skill === "listening" ? "🔊 " : "📄 "}${leftLabel[0]}</button>
                ${leftLabel[1] ? `<button data-v="all">📄 ${leftLabel[1]}</button>` : ""}
              </div>
              ${skill === "listening" ? `<div class="res-audio">
                <button class="play" title="Phát">${icon.play}</button>
                <button class="ibtn" data-act="back10" title="Lùi 10 giây">−10s</button>
                <span class="time cur">00:00</span>
                <div class="seek"><i></i></div>
                <span class="time dur">00:00</span>
                <button class="ibtn" data-act="rate" title="Tốc độ">1x</button>
                <audio preload="metadata"></audio>
              </div>` : ""}
              <div class="res-left-body"></div>
            </div>
            <div class="res-right">
              <div class="res-parts"></div>
              <div class="res-right-body"></div>
            </div>
          </div>
        </div>
      </div>`);
      app.replaceChildren(page);
      page.querySelector('[data-a="retry"]').onclick = () => { if (confirm("Xoá bài làm và làm lại từ đầu?")) retry(); };

      let part = 0, leftView = "q";
      const leftBody = page.querySelector(".res-left-body"), rightBody = page.querySelector(".res-right-body");
      const partsEl = page.querySelector(".res-parts");

      // audio replay for the part being reviewed
      const resAudio = page.querySelector(".res-audio audio");
      if (resAudio) {
        const bar = page.querySelector(".res-audio"), playBtn = bar.querySelector(".play");
        const cur = bar.querySelector(".cur"), dur = bar.querySelector(".dur");
        const seek = bar.querySelector(".seek"), fill = seek.querySelector("i");
        const rates = [0.75, 1, 1.25, 1.5];
        playBtn.onclick = () => resAudio.paused ? resAudio.play() : resAudio.pause();
        resAudio.onplay = () => playBtn.innerHTML = icon.pause;
        resAudio.onpause = () => playBtn.innerHTML = icon.play;
        resAudio.onloadedmetadata = () => dur.textContent = fmt(resAudio.duration);
        resAudio.ontimeupdate = () => { cur.textContent = fmt(resAudio.currentTime); fill.style.width = (resAudio.currentTime / resAudio.duration * 100 || 0) + "%"; };
        seek.onclick = (e) => { const r = seek.getBoundingClientRect(); if (resAudio.duration) resAudio.currentTime = (e.clientX - r.left) / r.width * resAudio.duration; };
        bar.querySelector('[data-act="back10"]').onclick = () => { resAudio.currentTime = Math.max(0, resAudio.currentTime - 10); };
        const rateBtn = bar.querySelector('[data-act="rate"]');
        rateBtn.onclick = () => { const i = (rates.indexOf(resAudio.playbackRate) + 1) % rates.length; resAudio.playbackRate = rates[i]; rateBtn.textContent = rates[i] + "x"; };
      }
      const loadPartAudio = () => {
        if (!resAudio) return;
        if (!sections[part].audio) { resAudio.removeAttribute("src"); resAudio.load(); return; }
        const src = encodeURI((book.audioDir || "") + sections[part].audio);
        if (!resAudio.src.endsWith(src)) {
          const rate = resAudio.playbackRate;
          resAudio.src = src; resAudio.load(); resAudio.playbackRate = rate;
          page.querySelector(".res-audio .cur").textContent = "00:00";
          page.querySelector(".res-audio .seek i").style.width = "0";
        }
      };

      page.querySelectorAll(".res-subtabs button").forEach(b => b.onclick = () => {
        leftView = b.dataset.v;
        page.querySelectorAll(".res-subtabs button").forEach(x => x.classList.toggle("on", x === b));
        drawLeft();
      });

      function userAns(q, g) {
        if (g.type === "multi") {
          return multiAssign(g)[q].pick;
        }
        return st.answers[q] ?? "";
      }
      function drawLeft() {
        const sec = sections[part];
        if (sec.sourcePages && (skill === "reading" || !sec.script)) {
          leftBody.innerHTML = paperHtml(sec);
          bindPaper(leftBody, sec);
          return;
        }
        if (skill === "reading") {
          leftBody.innerHTML = `<div class="res-passage">${sec.text}</div>`;
          return;
        }
        if (!hasScript || !sec.script) {
          leftBody.innerHTML = `<div class="res-empty">Transcript cho phần này đang được cập nhật…</div>`;
          return;
        }
        const tmp = document.createElement("div");
        tmp.innerHTML = sec.script;
        if (leftView === "all") {
          leftBody.innerHTML = `<div class="res-label">${label.toUpperCase()} ${num(part)}</div><div class="res-script">${sec.script}</div>`;
          return;
        }
        let out = `<div class="res-label">${label.toUpperCase()} ${num(part)}</div>`;
        for (const q of sectionQs(sec)) {
          const marks = [...tmp.querySelectorAll(`[data-q~="${q}"]`)];
          const lines = [...new Set(marks.map(m => m.closest("p") || m.parentElement))];
          const html = lines.length ? lines.map(l => {
            const c = l.cloneNode(true);
            c.querySelectorAll("[data-q]").forEach(x => { if (!x.dataset.q.split(" ").includes(String(q))) x.replaceWith(...x.childNodes); });
            return c.innerHTML;
          }).join(" … ") : `<span class="muted">(không có đoạn trích riêng)</span>`;
          out += `<div class="tq" data-tq="${q}"><span class="tq-n">Q${q}</span><p>${html}</p></div>`;
        }
        leftBody.innerHTML = out;
      }
      const entryInfo = {};
      // Vietnamese explanation from the source book, when the data has one
      function explainBlock(q) {
        const e = data.explain && data.explain[q];
        if (!e) return "";
        const row = (k, lab) => e[k] ? `<div class="ex-row"><b>${lab}</b> ${esc(e[k])}</div>` : "";
        return `<details class="rq-exp"><summary>💡 Giải thích</summary>${row("quote", "Trích dẫn:")}${row("vi", "Dịch:")}${row("why", "Vì sao:")}${row("kw", "Từ khoá:")}</details>`;
      }
      // all choices for MCQ / choose-TWO / matching-with-a-list, marked right / her pick
      function optionsBlock(g, q) {
        let opts, keys, picks;
        if (g.type === "mcq") {
          const it = g.items.find(x => x.q === q);
          opts = it.options.map((o, i) => [LETTERS[i], o]);
          keys = [norm(displayAns(data.answers[q]))];
          picks = st.answers[q] ? [norm(st.answers[q])] : [];
        } else if (g.type === "multi") {
          if (q !== g.qs[0]) return `<div class="rq-optnote">Các lựa chọn: xem ở Q${g.qs[0]}</div>`;
          opts = g.options.map((o, i) => [LETTERS[i], o]);
          keys = g.qs.map(x => norm(data.answers[x]));
          picks = (st.answers["m" + g.qs[0]] || []).map(norm);
        } else if (g.box && (g.type === "match" || (g.type === "html" && g.letters))) {
          opts = g.box;
          keys = [norm(displayAns(data.answers[q]))];
          picks = st.answers[q] ? [norm(st.answers[q])] : [];
        } else return "";
        return `<div class="rq-opts">${opts.map(([k, txt]) => {
          const K = norm(k), right = keys.includes(K), mine = picks.includes(K);
          const cls = right ? (mine ? "right mine" : "right") : (mine ? "wrong mine" : "");
          const tag = right && mine ? "✓ bạn chọn" : right ? "✓ đáp án" : mine ? "✕ bạn chọn" : "";
          return `<div class="rq-opt ${cls}"><span class="L">${esc(k)}</span><span class="t">${txt}</span>${tag ? `<span class="tg">${tag}</span>` : ""}</div>`;
        }).join("")}</div>`;
      }
      function drawRight() {
        const sec = sections[part];
        const qs = sectionQs(sec);
        const ok = qs.filter(isRight).length;
        partsEl.innerHTML = `${sections.map((_, i) => `<button class="res-chip${i === part ? " on" : ""}" data-p="${i}">${label.toUpperCase()} ${num(i)}</button>`).join("")}<span class="res-line"></span><span class="res-count">${ok}/${qs.length} đúng</span>`;
        partsEl.querySelectorAll(".res-chip").forEach(b => b.onclick = () => { part = +b.dataset.p; draw(); });
        let out = "";
        for (const g of sec.groups) {
          const qs2 = groupQs(g);
          for (const q of qs2) {
            const status = isRight(q) ? "ok" : (g.type === "multi" ? ((st.answers["m" + g.qs[0]] || []).length ? "bad" : "skip") : (hasAnswer(q) ? "bad" : "skip"));
            const icon = { ok: "✓", bad: "✕", skip: "–" }[status];
            const ua = userAns(q, g);
            const key2 = displayAns(data.answers[q]);
            const isLetter = ["mcq", "multi", "match"].includes(g.type) || (g.type === "html" && g.letters);
            const keyShow = isLetter ? explainLetter(g, q, key2) : key2.replace(/\(([^)]*)\)/g, "$1");
            const alts = String(data.answers[q]).split("|");
            const keyFull = isLetter ? keyShow : alts.slice(0, 2).join(" / ");
            const uaShow = status === "skip" ? `<i>bỏ qua</i>` : `<span class="ua">${esc(ua)}</span>`;
            const firstWrong = st.wrongEver[q];
            const needNote = status === "bad" || firstWrong != null;
            const eid = `${book.id}-${test.n}-${skill}-${q}`;
            const ent = errlog.get()[eid] || {};
            const ctx = contextFor(g, q);
            out += `<div class="rq ${status}${firstWrong != null && status === "ok" ? " fixed" : ""}" data-rq="${q}">
              <div class="rq-head"><span class="rq-ic">${icon}</span><span class="rq-n">Q${q}</span>${status === "ok" ? "" : uaShow}<span class="rq-key">${esc(keyFull)}</span>${firstWrong != null && status === "ok" ? `<span class="rq-first">lần đầu sai: <s>${esc(firstWrong)}</s></span>` : ""}</div>
              <div class="rq-ctx">${esc(ctx)}</div>
              ${optionsBlock(g, q)}
              ${explainBlock(q)}
              ${needNote ? `<div class="rq-note" data-eid="${eid}">
                <select data-f="type"><option value="">Loại lỗi…</option>${ERROR_TYPES.map(x => `<option${ent.type === x ? " selected" : ""}>${x}</option>`).join("")}</select>
                <textarea data-f="note" rows="2" placeholder="Vì sao sai? (vd: nghe nhầm 'fifteen' thành 'fifty', không biết từ 'irrigation'…)">${esc(ent.note || "")}</textarea>
              </div>` : ""}
            </div>`;
            entryInfo[eid] = { id: eid, book: book.id, test: test.n, skill, part: num(sections.indexOf(sec)), q, question: ctx,
              yourAnswer: status === "skip" ? "" : String(ua), firstWrongAnswer: firstWrong ?? null, correct: keyFull, stillWrong: status !== "ok" };
          }
        }
        rightBody.innerHTML = out;
        // every wrong / once-wrong question is logged automatically; note & type are added when she writes them
        rightBody.querySelectorAll(".rq-note").forEach(box => errlog.put({ ...entryInfo[box.dataset.eid] }));
        rightBody.querySelectorAll(".rq-note").forEach(box => {
          box.onclick = (e) => e.stopPropagation();
          const saveNote = () => {
            const f = {}; box.querySelectorAll("[data-f]").forEach(x => f[x.dataset.f] = x.value.trim());
            errlog.put({ ...entryInfo[box.dataset.eid], ...f, updated: Date.now() });
          };
          box.querySelectorAll("[data-f]").forEach(x => { x.oninput = saveNote; x.onchange = saveNote; });
        });
        rightBody.querySelectorAll(".rq").forEach(c => c.onclick = () => {
          const t = leftBody.querySelector(`[data-tq="${c.dataset.rq}"]`);
          if (!t) return;
          leftBody.querySelectorAll(".tq.hl").forEach(x => x.classList.remove("hl"));
          t.classList.add("hl");
          t.scrollIntoView({ behavior: "smooth", block: "center" });
        });
      }
      function draw() { loadPartAudio(); drawLeft(); drawRight(); leftBody.scrollTop = 0; rightBody.scrollTop = 0; }
      draw();
      window.scrollTo(0, 0);
    }
  }

  // ---------- writing study & model viewer ----------
  const LINKERS_LIST = [
    "Overall, it is clear that", "Overall, while", "Overall,", "Overall",
    "At first glance, it is evident that", "At first glance,", "At first glance",
    "In terms of", "Regarding", "In contrast,", "In contrast", "By contrast,", "By contrast",
    "By comparison,", "By comparison", "Similarly,", "Similarly", "Likewise,", "Likewise",
    "However,", "However", "Furthermore,", "Furthermore", "Moreover,", "Moreover",
    "In addition,", "In addition", "On the other hand,", "On the other hand",
    "In conclusion,", "In conclusion", "Looking first at", "As can be seen from",
    "A closer look at the maps reveals that", "A closer look reveals that",
    "It is also noticeable that", "It is worth noting that", "Concerning the", "Concerning"
  ];
  const VOCAB_LIST = [
    "increased slightly", "increased noticeably", "increased markedly", "increased",
    "experienced an increase", "experienced a growth", "experienced positive growth", "experienced rather minimal increases",
    "saw a growth", "saw an increase", "rose noticeably", "rose slightly", "rose markedly", "rose",
    "climbing to", "climbing", "doubled", "doubling", "tripled", "surged",
    "decreased slightly", "decreased", "declined noticeably", "declined from", "declined",
    "dropped substantially", "dropped to", "dropped", "fell dramatically", "fell to", "fell",
    "plummeted by", "plummeted", "dwindled to", "dwindled", "downsized to", "downsized",
    "remained stable at", "remained stable", "remained unaltered", "remained untouched",
    "remained unmodified", "remained intact", "intact",
    "recorded the highest number", "recorded the highest", "had the highest", "had the lowest",
    "stood under", "accounted for the largest", "accounted for", "represented the largest",
    "represented nearly", "represented", "dominated", "prevalence of", "far exceeding",
    "underwent significant transformation", "underwent significant changes", "underwent transformation",
    "underwent", "repurposed into", "relocated to", "transformed into", "replaced with",
    "cleared to make way for", "give way to", "reconstructed", "demolished"
  ];

  function annotateText(html) {
    if (!html) return "";
    let res = html;
    // Replace Overview paragraphs
    res = res.replace(/<p>(Overall[\s\S]*?)<\/p>/gi, '<div class="overview-box"><small class="overview-lbl">📌 TỔNG QUAN / OVERVIEW (ĐIỂM NHÌN TOÀN CẢNH)</small><p>$1</p></div>');
    res = res.replace(/<p>(At first glance[\s\S]*?)<\/p>/gi, '<div class="overview-box"><small class="overview-lbl">📌 TỔNG QUAN / OVERVIEW (ĐIỂM NHÌN TOÀN CẢNH)</small><p>$1</p></div>');

    // Highlight linkers
    for (const lk of LINKERS_LIST) {
      const re = new RegExp(`\\b(${lk.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})\\b`, "gi");
      res = res.replace(re, '<mark class="hl-linker" title="Từ nối liên kết">$1</mark>');
    }
    // Highlight key vocab
    for (const vb of VOCAB_LIST) {
      const re = new RegExp(`\\b(${vb.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})\\b`, "gi");
      res = res.replace(re, '<span class="hl-vocab" title="Từ vựng mô tả xu hướng / điểm nhấn">$1</span>');
    }
    return res;
  }

  function annotatePrompt(promptHtml) {
    if (!promptHtml) return "";
    let res = promptHtml;
    res = res.replace(/(Summarise the information by selecting and reporting the main features.*?where relevant\.)/gi, '<span class="hl-prompt-instr">$1</span>');
    res = res.replace(/(Summarize the information by selecting and reporting the main features.*?where relevant\.)/gi, '<span class="hl-prompt-instr">$1</span>');
    res = res.replace(/(To what extent do you agree or disagree\?)/gi, '<span class="hl-prompt-instr">$1</span>');
    res = res.replace(/(Discuss both sides and give your own opinion\.)/gi, '<span class="hl-prompt-instr">$1</span>');
    res = res.replace(/(Discuss both sides and give your opinion\.)/gi, '<span class="hl-prompt-instr">$1</span>');
    return res;
  }

  function renderWriting(app, book, test) {
    const key = `ielts:${book.id}:${test.n}:writing`;
    const saved = store.get(key, { task: 0, text: {}, hlOn: true, mode: "study" });
    if (saved.hlOn === undefined) saved.hlOn = true;
    if (!saved.mode) saved.mode = "study";

    document.title = `${book.id > 100 ? "Recent Writing" : "C" + book.id} T${test.n} · IELTS cho Mập`;
    let chosenCountdown = store.get(`${key}:timerDur`, 3600);

    const prevTest = book.tests.find(t => t.n === test.n - 1);
    const nextTest = book.tests.find(t => t.n === test.n + 1);

    const shell = h(`<div class="shell writing-study-shell">
      <div class="topbar"><div class="row">
        <a class="ibtn" href="#/" title="Quay lại danh sách">${icon.back}</a>
        <div class="parts"></div>
        <div class="w-nav-btns" style="display:flex;gap:6px;align-items:center;margin-left:auto">
          ${prevTest ? `<a class="ibtn" href="#/${book.id}/${prevTest.n}/writing" title="Bài trước: Test ${prevTest.n}">← Test ${prevTest.n}</a>` : ""}
          ${nextTest ? `<a class="ibtn" href="#/${book.id}/${nextTest.n}/writing" title="Bài tiếp: Test ${nextTest.n}">Test ${nextTest.n} →</a>` : ""}
          <button class="chip${saved.hlOn ? " on" : ""}" data-a="toggle-hl" title="Bật/Tắt gạch chân từ khóa & điểm chính">✨ Gạch chân từ khóa: <b class="hl-state">${saved.hlOn ? "BẬT" : "TẮT"}</b></button>
          <button class="chip${saved.mode === "write" ? " on" : ""}" data-a="toggle-mode" title="Chuyển chế độ viết thử">✍️ ${saved.mode === "write" ? "Chế độ viết" : "Viết thử"}</button>
          ${toolsHtml('<span class="wc timer-free"></span>', { duration: chosenCountdown })}
        </div>
      </div></div>
      <div class="sheet writing-sheet">
        <div class="sheet-head">
          <div><b class="ttl"></b> <span class="range"></span></div>
          <div class="src">${esc(book.title)} – ${esc(testName(test))}</div>
        </div>
        <div class="panes"></div>
      </div>
    </div>`);

    app.replaceChildren(shell);

    const timerEl = shell.querySelector(".timer");
    const launchTimer = (dur) => { startTimer(timerEl, key + ":time", dur); };
    wireTools(shell, (newDur) => {
      chosenCountdown = newDur;
      store.set(`${key}:timerDur`, newDur);
      store.set(key + ":time", 0);
      launchTimer(newDur);
    });
    launchTimer(chosenCountdown);

    const show = (i) => {
      saved.task = i; store.set(key, saved);
      const t = test.writing[i];
      shell.querySelector(".ttl").textContent = `Writing Task ${t.task}${t.type ? ` · ${t.type}` : ""}`;
      shell.querySelector(".range").textContent = `· ${t.minutes} phút · tối thiểu ${t.words} từ`;
      
      const parts = shell.querySelector(".parts");
      if (test.writing.length > 1) {
        parts.replaceChildren(...test.writing.map((w, j) => {
          const c = h(`<button class="chip${j === i ? " on" : ""}">TASK ${w.task}</button>`);
          c.onclick = () => show(j);
          return c;
        }));
      } else {
        parts.replaceChildren(h(`<span class="chip on">TASK ${t.task}</span>`));
      }

      // Left pane: Prompt & Image & Analysis Tips
      const promptRendered = saved.hlOn ? annotatePrompt(t.prompt) : t.prompt;
      const left = h(`<div class="pane passage writing-left-pane">
        <div class="w-meta-box">
          <span class="w-badge task${t.task}">Task ${t.task}</span>
          <span class="w-badge type">${esc(t.type || "General")}</span>
                    <span class="w-badge req">${t.minutes} phút · ${t.words}+ từ</span>
        </div>
        <div class="w-prompt-card">${promptRendered}</div>
        ${t.image ? `<div class="writing-img-wrap" title="Nhấp vào hình để phóng to">
          <img class="fig writing-img" src="${t.image}" alt="IELTS Writing Diagram">
          <div class="img-hint">🔍 Nhấp vào hình để xem kích thước lớn</div>
        </div>` : ""}
        <div class="w-tips-card">
          <b>💡 Hướng dẫn cấu trúc chuẩn ${t.task === 1 ? "Task 1" : "Task 2"}:</b>
          ${t.task === 1 ? `
          <ul style="margin:6px 0 0;padding-left:20px;font-size:14px;color:var(--muted)">
            <li><b>Mở bài (1 câu):</b> Diễn đạt lại (paraphrase) đề bài.</li>
            <li><b>Tổng quan Overview (1-2 câu):</b> Nêu 2-3 đặc điểm nổi bật nhất (xu hướng chính, mức cao nhất/thấp nhất), <i>tuyệt đối không đưa số liệu chi tiết</i>.</li>
            <li><b>Thân bài 1 (3-4 câu):</b> Gom nhóm và phân tích chi tiết nhóm số liệu / đối tượng thứ nhất.</li>
            <li><b>Thân bài 2 (3-4 câu):</b> So sánh và phân tích nhóm số liệu / đối tượng còn lại.</li>
          </ul>` : `
          <ul style="margin:6px 0 0;padding-left:20px;font-size:14px;color:var(--muted)">
            <li><b>Mở bài (2 câu):</b> Giới thiệu bối cảnh tranh luận & tuyên bố quan điểm cá nhân rõ ràng.</li>
            <li><b>Thân bài 1 (4-5 câu):</b> Phát triển luận điểm thứ nhất với lập luận logic & ví dụ cụ thể.</li>
            <li><b>Thân bài 2 (4-5 câu):</b> Phát triển luận điểm thứ hai / khía cạnh phản biện hoặc quan điểm ủng hộ.</li>
            <li><b>Kết bài (1-2 câu):</b> Khẳng định lại quan điểm và tóm lược lý do chính.</li>
          </ul>`}
        </div>
      </div>`);

      // Right pane: Study mode (Sample & Keywords) OR Write mode
      const rawSample = t.sample || "<p class=\"muted\">Chưa có bài mẫu cho đề thi này.</p>";
      const sampleRendered = saved.hlOn ? annotateText(rawSample) : rawSample;
      
      const right = h(`<div class="pane writing-right-pane">
        <div class="w-study-view"${saved.mode === "write" ? " style=\"display:none\"" : ""}>
          <div class="w-sample-header">
            <div>
              <b style="color:var(--red);font-size:17px">🌟 Bài mẫu Band 8.5+ & Từ khóa</b>
              <div style="font-size:13px;color:var(--muted);margin-top:2px">Được tuyển chọn từ đề thi thật, chuẩn cấu trúc phân tích tiêu chuẩn Cambridge</div>
            </div>
          </div>
          <div class="w-sample-body">${sampleRendered}</div>
        </div>
        <div class="w-write-view"${saved.mode !== "write" ? " style=\"display:none\"" : ""}>
          <div class="write-wrap">
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600;font-size:14px">✍️ Khu vực viết thử của bạn</span>
              <span class="wc timer-free">0 từ</span>
            </div>
            <textarea placeholder="Viết bài phân tích của bạn ở đây…"></textarea>
          </div>
        </div>
      </div>`);

      // Setup textarea & word counter
      const ta = right.querySelector("textarea"), wc = right.querySelector(".wc");
      ta.value = saved.text[i] || "";
      const count = () => {
        const n = (ta.value.match(/\S+/g) || []).length;
        wc.textContent = `${n} từ`;
        wc.style.color = n >= t.words ? "var(--ok)" : "";
      };
      ta.oninput = () => { saved.text[i] = ta.value; store.set(key, saved); count(); };
      count();

      // Setup Lightbox for image
      const imgWrap = left.querySelector(".writing-img-wrap");
      if (imgWrap) {
        imgWrap.onclick = () => {
          const modal = h(`<div class="modal writing-lightbox" style="display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,0.85);z-index:9999;position:fixed;inset:0;padding:20px;cursor:zoom-out">
            <img src="${t.image}" alt="Diagram zoom" style="max-width:95vw;max-height:92vh;border-radius:8px;background:#fff;box-shadow:0 8px 32px rgba(0,0,0,0.5)">
          </div>`);
          modal.onclick = () => modal.remove();
          document.body.append(modal);
        };
      }

      shell.querySelector(".panes").replaceChildren(left, right);
      closeNotePop();
      enableNotes(left, `${key}:notes:${i}`);
    };

    // Global toggle buttons in topbar
    const hlBtn = shell.querySelector('[data-a="toggle-hl"]');
    hlBtn.onclick = () => {
      saved.hlOn = !saved.hlOn;
      store.set(key, saved);
      hlBtn.classList.toggle("on", saved.hlOn);
      hlBtn.querySelector(".hl-state").textContent = saved.hlOn ? "BẬT" : "TẮT";
      show(saved.task || 0);
    };

    const modeBtn = shell.querySelector('[data-a="toggle-mode"]');
    modeBtn.onclick = () => {
      saved.mode = saved.mode === "write" ? "study" : "write";
      store.set(key, saved);
      modeBtn.classList.toggle("on", saved.mode === "write");
      modeBtn.innerHTML = `✍️ ${saved.mode === "write" ? "Đang viết thử" : "Viết thử"}`;
      show(saved.task || 0);
    };

    show(saved.task || 0);
  }

  // ---------- speaking ----------
  function renderSpeaking(app, book, test) {
    document.title = `${book.id > 100 ? "Real Test" : "C" + book.id} T${test.n} Speaking · IELTS cho Mập`;
    const shell = h(`<div class="shell">
      <div class="topbar"><div class="row">
        <a class="ibtn" href="#/" title="Quay lại">${icon.back}</a>
        <div class="parts"><span class="chip on">SPEAKING</span></div>
        ${toolsHtml()}
      </div></div>
      <div class="sheet">
        <div class="sheet-head"><div><b>Speaking</b> <span class="range">· Part 1 – 3</span></div><div class="src">${esc(book.title)} – ${esc(testName(test))}</div></div>
        <div class="panes"><div class="pane"><div class="group"><div class="group-body">${test.speaking}</div></div></div></div>
      </div>
    </div>`);
    app.replaceChildren(shell);
    wireTools(shell);
    startTimer(shell.querySelector(".timer"), `ielts:${book.id}:${test.n}:speaking:time`, 0);
    enableNotes(shell.querySelector(".pane"), `ielts:${book.id}:${test.n}:speaking:notes`);
  }

  // ---------- router ----------
  function route() {
    document.querySelectorAll("audio").forEach(audio => audio.pause());
    clearInterval(timerId);
    closeNotePop();
    document.querySelectorAll(".modal").forEach(m => m.remove());
    const app = document.getElementById("app");
    if (location.hash === "#/scores") return renderScores(app);
    if (location.hash === "#/errors") return renderErrors(app);
    const [, bid, tn, skill, mode, mode2, mode3] = location.hash.split("/");
    const book = books.find(b => b.id === +bid);
    const test = book?.tests.find(t => t.n === +tn);
    if (!book || !test || !test[skill]) return renderHome(app);
    if (skill === "writing") return renderWriting(app, book, test);
    if (skill === "speaking") return renderSpeaking(app, book, test);
    if (skill === "listening" && !mode) return chooseListeningMode(app, book, test);
    renderQuiz(app, book, test, skill, mode, mode2, mode3);
  }

  const linkedParts = [];
  function resolveLinkedParts() {
    for (const [bookId, items] of linkedParts) {
      const b = books.find(x => x.id === bookId);
      if (!b) continue;
      for (const it of items) {
        const srcBook = books.find(x => x.id === it.book);
        const src = srcBook?.tests.find(t => t.n === it.test);
        const skill = it.skill || "listening";
        const part = skill === "reading" ? src?.reading?.passages?.[it.part - 1] : src?.listening?.parts?.[it.part - 1];
        if (!part || b.tests.some(t => t.n === it.n)) continue;
        const qs = sectionQs(part);
        const answers = Object.fromEntries(qs.map(q => [q, src[skill].answers[q]]));
        const test = { n: it.n, name: it.name || part.title, linked: { book: it.book, test: it.test, part: it.part, skill } };
        if (skill === "reading") {
          const explain = src.reading.explain ? Object.fromEntries(qs.filter(q => src.reading.explain[q]).map(q => [q, src.reading.explain[q]])) : null;
          test.reading = { passages: [part], answers, ...(explain ? { explain } : {}) };
        } else {
          test.listening = { parts: [{ ...part, audio: part.audio ? (srcBook.audioDir || "") + part.audio : part.audio }], answers };
        }
        b.tests.push(test);
      }
      b.tests.sort((x, y) => x.n - y.n);
    }
  }

  return {
    addBook(b) { books.push(b); },
    setAudioStarts(starts) {
      Object.entries(starts).forEach(([id, offsets]) => {
        const [bid, tn] = id.split("-").map(Number);
        const parts = books.find(b => b.id === bid)?.tests.find(t => t.n === tn)?.listening?.parts;
        offsets.forEach((start, i) => { if (parts?.[i]) parts[i].audioStart = start; });
      });
    },
    // attach Listening transcripts (one HTML string per part; answers wrapped in <b data-q="n">)
    addScripts(bookId, n, scripts) {
      const t = books.find(x => x.id === bookId)?.tests.find(x => x.n === n);
      if (t?.listening) scripts.forEach((s, i) => { if (t.listening.parts[i]) t.listening.parts[i].script = s; });
    },
    // attach a Reading test to an already-added book (data/cNN-reading.js)
    addReading(bookId, n, reading, name) {
      const b = books.find(x => x.id === bookId);
      let t = b.tests.find(x => x.n === n);
      if (!t) { t = { n }; b.tests.push(t); b.tests.sort((a, c) => a.n - c.n); }
      t.reading = reading;
      if (name) t.name = name;
    },
    setQuestionTypeOverrides(overrides) { Object.assign(QUESTION_TYPE_OVERRIDES, overrides); },
    // Focus can reuse Listening parts from other books; they are built once every data file has loaded,
    // so transcripts, audio offsets and later fixes to the original part all carry over.
    addLinkedParts(bookId, items) { linkedParts.push([bookId, items]); },
    start() { resolveLinkedParts(); applyPrefs(); window.addEventListener("hashchange", route); route(); }
  };
})();
