// Load every data/*.js file the way index.html does (with a stub IELTS object) and print the
// combined books as JSON, so Python tools can read the site's data.
// usage: node tools/dump_data.js [file.js ...]   (default: the files listed in index.html)
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..");
let files = process.argv.slice(2);
if (!files.length) {
  const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
  files = [...html.matchAll(/"(data\/[^"]+\.js)"/g)].map(m => m[1]);
}
const books = [];
const IELTS = {
  setAudioStarts: starts => Object.entries(starts).forEach(([id, offsets]) => {
    const [bid, tn] = id.split("-").map(Number);
    const parts = books.find(b => b.id === bid)?.tests.find(t => t.n === tn)?.listening?.parts;
    offsets.forEach((start, i) => { if (parts?.[i]) parts[i].audioStart = start; });
  }),
  setQuestionTypeOverrides: () => {},
  addBook: b => books.push(b),
  addScripts: (id, n, scripts) => {
    const t = books.find(x => x.id === id)?.tests.find(x => x.n === n);
    if (t?.listening) scripts.forEach((s, i) => { if (t.listening.parts[i]) t.listening.parts[i].script = s; });
  },
  addReading: (id, n, reading, name) => {
    const b = books.find(x => x.id === id);
    let t = b.tests.find(x => x.n === n);
    if (!t) { t = { n }; b.tests.push(t); }
    t.reading = reading;
    if (name) t.name = name;
  },
  addLinkedParts: (id, items) => linked.push([id, items]),
};
const linked = [];
for (const f of files) new Function("IELTS", fs.readFileSync(path.join(root, f), "utf8"))(IELTS);
// same as app.js resolveLinkedParts: a Focus test made of one Listening part from another book
for (const [id, items] of linked) {
  const b = books.find(x => x.id === id);
  for (const it of items) {
    const srcBook = books.find(x => x.id === it.book), src = srcBook?.tests.find(t => t.n === it.test);
    const skill = it.skill || "listening";
    const part = skill === "reading" ? src?.reading?.passages?.[it.part - 1] : src?.listening?.parts?.[it.part - 1];
    if (!b || !part) { console.error(`linked part not found: ${JSON.stringify(it)}`); continue; }
    if (skill === "reading") b.tests.push({ n: it.n, name: it.name || part.title, linked: it, reading: { passages: [part], answers: src.reading.answers } });
    else b.tests.push({ n: it.n, name: it.name || part.title, linked: it,
      listening: { parts: [{ ...part, audio: part.audio ? (srcBook.audioDir || "") + part.audio : part.audio }], answers: src.listening.answers } });
  }
}
process.stdout.write(JSON.stringify(books));
