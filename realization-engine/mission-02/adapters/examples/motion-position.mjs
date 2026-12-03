/** Presentación horizontal sobre un elemento dedicado: conserva posición, no velocidad. */
export function createPositionAnimator(element, { duration = 260, easing = 'cubic-bezier(.2,.7,.2,1)' } = {}) {
  if (!(element instanceof HTMLElement)) throw new TypeError('element');
  if (!Number.isFinite(duration) || duration < 0) throw new RangeError('duration');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let animation = null, disposed = false;
  const renderedX = () => {
    const transform = getComputedStyle(element).transform;
    return transform === 'none' ? 0 : new DOMMatrixReadOnly(transform).m41;
  };
  let target = renderedX();
  const cancel = () => { animation?.cancel(); animation = null; };
  function present(x, { immediate = false } = {}) {
    if (disposed) throw new Error('disposed');
    if (!Number.isFinite(x)) throw new TypeError('target');
    const from = renderedX();
    target = x;
    cancel();
    element.style.transform = `translateX(${x}px)`;
    if (immediate || preference.matches || duration === 0 || from === x) return;
    const current = element.animate([
      { transform: `translateX(${from}px)` },
      { transform: `translateX(${x}px)` }
    ], { duration, easing });
    animation = current;
    current.finished.then(() => { if (animation === current) animation = null; }, () => {});
  }
  const change = () => { if (preference.matches && !disposed) present(target, { immediate: true }); };
  preference.addEventListener('change', change);
  return {
    present,
    snapshot: () => ({ target, renderedX: renderedX(), active: Boolean(animation), reduced: preference.matches }),
    dispose() {
      if (disposed) return;
      const current = renderedX(); cancel();
      element.style.transform = `translateX(${current}px)`;
      preference.removeEventListener('change', change);
      disposed = true;
    }
  };
}
