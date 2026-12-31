// Desenha a grade de domicílios: Censo à esquerda da divisão, modelo à direita.
{
  const tela = document.getElementById('grade');
  const divisor = document.getElementById('divisor');
  const ctx = tela.getContext('2d');
  let dados;

  const desenhar = () => {
    if (!dados) return;
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const L = tela.clientWidth, A = tela.clientHeight;
    if (tela.width !== Math.round(L * dpr) || tela.height !== Math.round(A * dpr)) {
      tela.width = Math.round(L * dpr);
      tela.height = Math.round(A * dpr);
    }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, L, A);
    // cobre a área toda: o excesso é cortado nas bordas
    const lado = Math.max(L / dados.l, A / dados.a);
    const x0 = (L - lado * dados.l) * dados.focoX, y0 = (A - lado * dados.a) * dados.focoY;
    const f = divisor.value / 100;
    const corte = 22 + f * (L - 44);   // acompanha o centro do botão de 44 px
    for (let i = 0; i < dados.censo.length; i++) {
      const x = x0 + (i % dados.l) * lado, y = y0 + Math.floor(i / dados.l) * lado;
      if (x > L || y > A || x + lado < 0 || y + lado < 0) continue;
      const censo = x + lado / 2 < corte;
      const n = +(censo ? dados.censo : dados.modelo)[i];
      if (!n) continue;
      ctx.globalAlpha = 0.16 + 0.84 * (n / 9) ** 1.4;
      ctx.fillStyle = censo ? '#ffffff' : '#ffc21a';
      ctx.fillRect(x, y, lado * 0.88, lado * 0.88);
    }
    ctx.globalAlpha = 1;
  };

  fetch('/js/mapa.json').then(r => r.json()).then(d => { dados = { focoX: 0.62, focoY: 0.75, ...d }; desenhar(); });
  divisor.addEventListener('input', desenhar);
  const observador = new ResizeObserver(desenhar);
  observador.observe(tela);
}
