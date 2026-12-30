{
  const botoes = document.querySelectorAll('[data-filtro]');
  const itens = document.querySelectorAll('#lista > li');
  const quantos = document.getElementById('quantos');
  const filtrar = botao => {
    let n = 0;
    for (const b of botoes) b.setAttribute('aria-pressed', b === botao);
    for (const li of itens) {
      li.hidden = botao.dataset.filtro !== '' && li.dataset.tema !== botao.dataset.filtro;
      if (!li.hidden) n++;
    }
    quantos.textContent = n === 1 ? '1 projeto' : `${n} projetos`;
  };
  for (const b of botoes) b.addEventListener('click', () => filtrar(b));
}
