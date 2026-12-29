// "Fábrica de soluções" na largura exata do logo; avisa o render quando fontes e imagens carregaram
document.fonts.ready.then(async () => {
  const tag = document.querySelector('.tag'), logo = document.querySelector('.logo');
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => i.onload = i.onerror = r)));
  const n = tag.textContent.length, alvo = logo.getBoundingClientRect().width;
  tag.style.letterSpacing = '0px';
  const sobra = alvo - tag.getBoundingClientRect().width;
  tag.style.letterSpacing = (sobra / (n - 1)) + 'px';
  tag.style.marginRight = (-sobra / (n - 1)) + 'px';
  document.body.dataset.ok = 1;
});
