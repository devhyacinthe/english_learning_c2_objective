const form = document.querySelector('#test'), status = document.querySelector('#status');
const token = form.querySelector('[name=csrfmiddlewaretoken]').value;
const parts = [...form.querySelectorAll('.part')], tabs = document.querySelector('#tabs');
const wait = ms => new Promise(r => setTimeout(r, ms));
const audio = new Audio();
let step = 0, playing = null, loading = false, turn = 0, busy = false, submitting = false;

// Sauvegarde automatique
let timer;
async function save() {
  try {
    const r = await fetch(form.dataset.save, {method: 'POST', body: new FormData(form)});
    if (!r.ok) throw 0;
    status.textContent = 'Réponses enregistrées.';
  } catch { if (!submitting) status.textContent = "Enregistrement impossible. Vérifiez votre connexion."; }
}
form.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(save, 600); });

// Étapes
function show(i) {
  if (busy) return;
  audio.pause(); if (playing) reset(playing);
  step = i;
  parts.forEach((p, j) => p.hidden = j !== i);
  [...tabs.children].forEach((b, j) => j === i ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'));
  form.querySelector('#prev').hidden = i === 0;
  form.querySelector('#next').hidden = i === parts.length - 1;
  form.querySelector('#finish').hidden = i !== parts.length - 1;
  scrollTo(0, 0);
}
parts.forEach((p, i) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = p.dataset.name; b.onclick = () => show(i); tabs.append(b); });
form.querySelector('#prev').onclick = () => show(step - 1);
form.querySelector('#next').onclick = () => show(step + 1);

// Listening : écoutes limitées, décomptées par tentative
const limit = +form.dataset.plays;
const key = p => `plays-${form.dataset.pk}-${p.dataset.key}`;
const left = p => limit - (+localStorage.getItem(key(p)) || 0);
function reset(p) {
  playing = null; loading = false;
  const n = left(p), b = p.querySelector('button');
  b.textContent = 'Écouter'; b.disabled = n < 1;
  p.querySelector('progress').value = 0;
  showLeft(p);
}
function showLeft(p) {
  const n = left(p);
  p.querySelector('small').textContent = n < 1 ? "Plus d'écoute" : `${n} écoute${n > 1 ? 's' : ''} restante${n > 1 ? 's' : ''}`;
}
form.querySelectorAll('.player').forEach(p => {
  reset(p);
  p.querySelector('button').onclick = async e => {
    if (playing === p) {
      if (loading) return;
      if (audio.paused) { audio.play(); e.target.textContent = 'Pause'; } else { audio.pause(); e.target.textContent = 'Reprendre'; }
      return;
    }
    if (playing) { audio.pause(); reset(playing); }
    playing = p;
    const mine = ++turn, sound = loadSound(p.dataset.src), small = p.querySelector('small');
    try {
      if (!sound.src) {
        loading = true; e.target.textContent = 'Chargement…';
        try { await sound.ready; } finally { if (mine === turn) loading = false; }
        if (playing !== p || mine !== turn) return;  // autre audio ou autre étape choisis entre-temps
      }
      audio.src = sound.src; await audio.play(); localStorage.setItem(key(p), limit - left(p) + 1); e.target.textContent = 'Pause'; showLeft(p); }
    catch (err) {
      if (err.name === 'AbortError' || playing !== p || mine !== turn) return;
      reset(p);
      small.textContent = err.name === 'NotAllowedError' ? "L'audio est prêt : appuyez encore sur Écouter." : "L'audio n'a pas pu être chargé. Vérifiez votre connexion et réessayez.";
    }
  };
});
// Chargement à l'avance, deux par deux, dans l'ordre de la page
const queue = [...form.querySelectorAll('.player')].map(p => p.dataset.src);
async function preload() { while (queue.length) await loadSound(queue.shift()).ready.catch(() => {}); }
preload(); preload();
audio.ontimeupdate = () => { if (playing && audio.duration) playing.querySelector('progress').value = audio.currentTime / audio.duration; };
audio.onended = () => playing && reset(playing);

// Writing : nombre de mots
form.querySelectorAll('textarea').forEach(t => {
  const count = () => { const n = t.value.split(/\s+/).filter(Boolean).length; t.parentNode.querySelector('.count').textContent = `${n} mots, minimum ${t.dataset.min}`; };
  t.addEventListener('input', count); count();
});

// Speaking : préparation, enregistrement minuté, envoi
form.querySelectorAll('.speak').forEach(card => {
  const b = card.querySelector('button'), out = card.querySelector('[role=status]');
  let recorder = null, stopped = false;
  b.onclick = async () => {
    if (recorder) { stopped = true; return; }
    if (busy) { out.textContent = "Terminez d'abord l'enregistrement en cours."; return; }
    busy = true; stopped = false;
    let stream;
    try { stream = await navigator.mediaDevices.getUserMedia({audio: true}); }
    catch { busy = false; out.textContent = "Micro indisponible. Autorisez-le dans le navigateur, puis réessayez."; return; }
    b.disabled = true;
    for (let s = +card.dataset.prep; s > 0; s--) { out.textContent = `Préparation : ${s} s`; await wait(1000); }
    b.disabled = false; b.textContent = 'Arrêter';
    const chunks = []; recorder = new MediaRecorder(stream);
    recorder.ondataavailable = e => chunks.push(e.data);
    const ended = new Promise(r => recorder.onstop = r);
    recorder.start();
    for (let s = +card.dataset.seconds * 5; s > 0 && !stopped; s--) { out.textContent = `Parlez : ${Math.ceil(s / 5)} s`; await wait(200); }
    recorder.stop(); await ended; stream.getTracks().forEach(t => t.stop());
    const data = new FormData(); data.append('audio', new Blob(chunks, {type: recorder.mimeType}), 'a.webm');
    recorder = null;
    try {
      const r = await fetch(card.dataset.url, {method: 'POST', body: data, headers: {'X-CSRFToken': token}});
      if (!r.ok) throw 0;
      out.textContent = 'Réponse enregistrée'; b.textContent = 'Recommencer';
    } catch { out.textContent = "L'envoi a échoué. Recommencez."; b.textContent = 'Enregistrer'; }
    busy = false;
  };
});

form.addEventListener('submit', e => {
  if (busy) { e.preventDefault(); return; }
  const empty = [...form.querySelectorAll('fieldset')].filter(f => !f.querySelector(':checked') && !f.querySelector('input[type=text]')?.value.trim()).length;
  if (empty && !confirm(`${empty} question(s) sans réponse. Terminer quand même ?`)) { e.preventDefault(); return; }
  submitting = true; clearTimeout(timer);
});
tabs.hidden = parts.length < 2;
show(0);
