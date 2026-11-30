// TutorMelayu demo: loads the real improved dataset + evaluation metrics,
// browses/filters them, and answers by keyword retrieval over the dataset.
let DATA = [];
let EVAL = null;

const $ = (s) => document.querySelector(s);

// ---- Tabs ----
document.querySelectorAll('.tabs button').forEach((b) => {
  b.addEventListener('click', () => {
    document.querySelectorAll('.tabs button').forEach((x) => x.classList.remove('active'));
    document.querySelectorAll('.tab').forEach((x) => x.classList.remove('active'));
    b.classList.add('active');
    document.getElementById('tab-' + b.dataset.tab).classList.add('active');
  });
});

// ---- Load data ----
async function loadJSONL(url) {
  const res = await fetch(url);
  const text = await res.text();
  return text.trim().split('\n').filter(Boolean).map((l) => JSON.parse(l));
}

function esc(s) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

function renderMetrics() {
  if (!EVAL) return;
  const rows = [
    ['Jumlah contoh', EVAL.before.n, EVAL.after.n, 100],
    ['Instruksi unik', EVAL.before.unique_instructions, EVAL.after.unique_instructions, 100],
    ['Rata-rata kata jawaban', EVAL.before.avg_output_words, EVAL.after.avg_output_words, 25],
    ['Jawaban < 10 kata', EVAL.before.short_answers_lt10_words, EVAL.after.short_answers_lt10_words, 60],
    ['Punya system prompt (%)', EVAL.before.has_system_prompt_pct, EVAL.after.has_system_prompt_pct, 100],
    ['Punya label kesulitan (%)', EVAL.before.has_difficulty_pct, EVAL.after.has_difficulty_pct, 100],
    ['Tingkat duplikat (%)', EVAL.before.duplicate_rate * 100, EVAL.after.duplicate_rate * 100, 10],
  ];
  $('#metrics').innerHTML = rows.map(([label, b, a, max]) => {
    const pct = Math.min(100, Math.round((a / max) * 100));
    const better = label.includes('Jawaban <') || label.includes('duplikat') ? a <= b : a >= b;
    return `<div class="metric"><h3>${label}</h3>
      <div class="vals"><span class="before">${b}</span> → <span class="after">${a}</span> ${better ? '✓' : ''}</div>
      <div class="bar"><i style="width:${pct}%"></i></div></div>`;
  }).join('');
}

function renderCards() {
  const q = ($('#search').value || '').toLowerCase();
  const topic = $('#topicFilter').value;
  const lang = $('#langFilter').value;
  const rows = DATA.filter((r) =>
    (!topic || r.category === topic) &&
    (!lang || r.language === lang) &&
    (!q || (r.instruction + ' ' + r.output).toLowerCase().includes(q)));
  $('#count').textContent = `Menampilkan ${rows.length} dari ${DATA.length} contoh.`;
  $('#cards').innerHTML = rows.map((r) => `<div class="card">
    <h3>${esc(r.instruction)}</h3>
    <p class="ans">${esc(r.output)}</p>
    <div class="tags"><span class="tag">${esc(r.category)}</span>
    <span class="tag">${esc(r.language)}</span>
    <span class="tag">${esc(r.difficulty || '')}</span></div></div>`).join('')
    || '<p>Tidak ada contoh yang cocok.</p>';
}

['search', 'topicFilter', 'langFilter'].forEach((id) =>
  document.getElementById(id).addEventListener('input', renderCards));

// ---- Mock chat: keyword retrieval over the dataset ----
function tokens(s) {
  return s.toLowerCase().replace(/[^a-z0-9\s']/g, ' ').split(/\s+/).filter((w) => w.length > 2);
}
function answer(q) {
  const qt = new Set(tokens(q));
  let best = null, bestScore = 0;
  for (const r of DATA) {
    const it = new Set(tokens(r.instruction + ' ' + r.category));
    let score = 0;
    qt.forEach((w) => { if (it.has(w)) score += 1; });
    if (score > bestScore) { bestScore = score; best = r; }
  }
  return bestScore > 0 ? best : null;
}
function addMsg(text, who, src) {
  const div = document.createElement('div');
  div.className = 'msg ' + who;
  div.innerHTML = esc(text) + (src ? `<span class="src">Sumber dataset: “${esc(src)}”</span>` : '');
  $('#chatLog').appendChild(div);
  $('#chatLog').scrollTop = $('#chatLog').scrollHeight;
}
function ask(q) {
  if (!q.trim()) return;
  addMsg(q, 'user');
  const hit = answer(q);
  if (hit) addMsg(hit.output, 'bot', hit.instruction);
  else addMsg('Maaf, contoh yang cocok belum ada di dataset ini. Coba tanya tentang pecahan, fotosintesis, pantun, variabel, atau sejarah Riau.', 'bot');
}
$('#chatSend').addEventListener('click', () => { ask($('#chatText').value); $('#chatText').value = ''; });
$('#chatText').addEventListener('keydown', (e) => { if (e.key === 'Enter') { ask(e.target.value); e.target.value = ''; } });
document.querySelectorAll('.chips button').forEach((b) =>
  b.addEventListener('click', () => ask(b.dataset.q)));

// ---- Init ----
(async () => {
  try {
    DATA = await loadJSONL('../data/improved_dataset.jsonl');
    const res = await fetch('../data/evaluation.json');
    EVAL = await res.json();
    renderMetrics();
    renderCards();
  } catch (e) {
    $('#metrics').textContent = 'Gagal memuat data — jalankan lewat server lokal (python3 -m http.server) atau GitHub Pages.';
    $('#cards').textContent = 'Gagal memuat dataset.';
  }
})();
