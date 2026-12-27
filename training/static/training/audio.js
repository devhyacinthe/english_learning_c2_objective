// Télécharge chaque son en entier avant de le lire : certains hébergeurs ne gèrent pas
// les lectures partielles (Range), sans lesquelles Safari et les iPhone restent muets.
const sounds = new Map();
async function fetchSound(url) {
  for (let i = 1; ; i++) {
    try {
      const r = await fetch(url, {signal: AbortSignal.timeout(30000)});
      if (!r.ok) throw new Error(r.status);
      return URL.createObjectURL(new Blob([await r.arrayBuffer()]));
    } catch (err) {
      if (i === 3) throw err;
      await new Promise(done => setTimeout(done, 1000 * i));
    }
  }
}
function loadSound(url) {
  if (!sounds.has(url)) {
    const sound = {src: null};
    sound.ready = fetchSound(url).then(src => sound.src = src);
    sound.ready.catch(() => sounds.delete(url));  // un nouveau clic réessaiera
    sounds.set(url, sound);
  }
  return sounds.get(url);
}

// Lecteurs de la page de correction : chargés quand ils approchent de l'écran
const near = new IntersectionObserver(entries => entries.forEach(async e => {
  if (!e.isIntersecting) return;
  near.unobserve(e.target);
  try { e.target.src = await loadSound(e.target.dataset.src).ready; }
  catch { e.target.insertAdjacentHTML('afterend', "<p class=\"ko\">L'audio n'a pas pu être chargé. Rechargez la page.</p>"); }
}), {rootMargin: '300px'});
document.querySelectorAll('audio[data-src]').forEach(a => near.observe(a));
