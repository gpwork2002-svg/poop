{
  const o = document.getElementById('odo');
  if (o) {
    const [y, m, d] = o.dataset.since.split('-').map(Number);
    const start = new Date(y, m - 1, d), now = new Date();
    const days = Math.max(1, Math.floor((new Date(now.getFullYear(), now.getMonth(), now.getDate()) - start) / 864e5) + 1);
    o.textContent = String(days).padStart(4, '0');
  }
  document.addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey || /input|textarea/i.test(e.target.tagName)) return;
    const a = e.key === 'ArrowLeft' ? document.getElementById('prev') : e.key === 'ArrowRight' ? document.getElementById('next') : null;
    if (a) location.href = a.href;
  });
}
{
  for (const a of document.querySelectorAll('a.em')) {
    const addr = a.dataset.u + '@' + a.dataset.d;
    a.href = 'mailto:' + addr; a.textContent = addr;
  }
}
