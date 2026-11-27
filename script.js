(function(){
  const l = document.createElement('link'); l.rel = 'stylesheet';
  l.href = 'https://' + 'fonts.googleapis' + '.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500&family=Tajawal:wght@300;400&display=swap';
  document.head.appendChild(l);
  const s = document.createElement('script');
  s.src = 'https://' + 'cdn.jsdelivr' + '.net/npm/marked/marked.min.js';
  document.head.appendChild(s);
  window.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('a').forEach(a => { if(a.textContent.includes('Flow')) a.href = 'https://' + 'labs.google' + '/fx/tools/flow'; });
  });
})();

let mode = 'chat', depth = 'fast', minuteCalls = [];
const today = new Date().toDateString();
if (localStorage.getItem('yogo_day') !== today) {
  localStorage.setItem('yogo_day', today); localStorage.setItem('yogo_lim', 50); localStorage.setItem('yogo_used', 0);
}
let limit = Number(localStorage.getItem('yogo_lim') || 50), used = Number(localStorage.getItem('yogo_used') || 0);
function updateBar() {
  const b = document.getElementById('quota');
  if (b) b.innerHTML = `Messages: <b>${limit - used}/${limit}</b> <button onclick="watchAd()" class="m-btn" style="padding:2px 8px;margin-left:6px">🎁 +15 (Ad)</button>`;
}
function watchAd() { limit += 15; localStorage.setItem('yogo_lim', limit); updateBar(); alert(`✦ +15 messages added! Limit: ${limit}`); }
function toggleMenu() { document.getElementById('plusMenu').classList.toggle('show'); }
function setMode(m, el) { mode = m; document.querySelectorAll('.menu .m-btn').forEach(b => b.classList.remove('active')); el.classList.add('active'); }
function setDepth(d) { depth = d; document.getElementById('btnFast').classList.toggle('active', d === 'fast'); document.getElementById('btnDeep').classList.toggle('active', d === 'deep'); }
function mic() {
  const r = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  r.onresult = e => document.getElementById('q').value = e.results[0][0].transcript; r.start();
}
async function go() {
  const now = Date.now(); minuteCalls = minuteCalls.filter(t => now - t < 60000);
  if (minuteCalls.length >= 15) return alert('لقد بلغت الحد الأقصى في الدقيقة (15 رسالة). حاول بعد دقيقة.');
  if (used >= limit) return alert('Daily limit reached! Watch an ad for +15 messages.');
  const q = document.getElementById('q').value, out = document.getElementById('out'), img = document.getElementById('imgIn').files[0];
  if (!q && !img) return;
  minuteCalls.push(now); used++; localStorage.setItem('yogo_used', used); updateBar();
  document.getElementById('greet').style.display = 'none';
  out.innerHTML = `<div class="card">${depth === 'deep' ? '🔍 Deep Investigation (20s+)...' : '✦ Yogo Quick is verifying...'}</div>`;
  if (mode === 'img') {
    const u = 'https://' + 'image.pollinations' + `.ai/prompt/${encodeURIComponent(q)}?nologo=true`;
    out.innerHTML = `<div class="card"><img src="${u}"><a href="${u}" download="yogo.jpg" style="color:#e07a5f;display:block;margin-top:8px">Download Image</a></div>`; return;
  }
  const fd = new FormData(); fd.append('q', mode === 'sim' ? `Write complete HTML+JS live artifact for: ${q}. Code only.` : q); fd.append('depth', depth);
  if (img) fd.append('image', img);
  const res = await fetch('/ask', { method: 'POST', body: fd }), d = await res.json();
  if (mode === 'sim') {
    const c = d.reply.replace(/```html|```/g, ''), u = URL.createObjectURL(new Blob([c], {type: 'text/html'}));
    out.innerHTML = `<div class="card"><iframe src="${u}" height="360"></iframe><a href="${u}" download="artifact.html" style="color:#e07a5f;display:block;margin-top:8px">Download Artifact</a></div>`;
  } else {
    const html = window.marked ? marked.parse(d.reply) : d.reply.replace(/\n/g, '<br>');
    out.innerHTML = `<div class="card"><div style="color:#e07a5f;font-size:0.85rem;font-weight:500;margin-bottom:8px">✦ YOGO AI</div><div>${html}</div></div>`;
  }
}
window.onload = updateBar;
