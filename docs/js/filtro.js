// Filtra os projetos por técnica e tecnologia; o endereço guarda a escolha.
{
  const botoes = [...document.querySelectorAll('[data-tecnica]')];
  const lista = document.getElementById('tecnologia');
  const itens = [...document.querySelectorAll('#lista > li')];
  const quantos = document.getElementById('quantos');
  const vazio = document.getElementById('vazio');
  let tecnica = '';

  const filtrar = gravar => {
    let n = 0;
    for (const b of botoes) b.setAttribute('aria-pressed', b.dataset.tecnica === tecnica);
    for (const li of itens) {
      li.hidden = (tecnica && !li.dataset.tecnicas.split('|').includes(tecnica))
        || (lista.value && !li.dataset.ferramentas.split('|').includes(lista.value));
      if (!li.hidden) n++;
    }
    quantos.textContent = n === 1 ? '1 projeto' : `${n} projetos`;
    vazio.hidden = n > 0;
    if (!gravar) return;
    const q = new URLSearchParams();
    if (tecnica) q.set('tecnica', tecnica);
    if (lista.value) q.set('tecnologia', lista.value);
    history.replaceState(null, '', q.size ? `?${q}` : location.pathname);
  };

  const q = new URLSearchParams(location.search);
  if (botoes.some(b => b.dataset.tecnica === q.get('tecnica'))) tecnica = q.get('tecnica');
  if ([...lista.options].some(o => o.value === q.get('tecnologia'))) lista.value = q.get('tecnologia');
  for (const b of botoes) b.addEventListener('click', () => { tecnica = b.dataset.tecnica; filtrar(true); });
  lista.addEventListener('change', () => filtrar(true));
  document.getElementById('limpar').addEventListener('click', () => { tecnica = ''; lista.value = ''; filtrar(true); });
  filtrar(false);
}
