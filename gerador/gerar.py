"""Gera as páginas do site em docs/ a partir de conteudo.py.

Uso: python gerador/gerar.py
"""
import shutil
from collections import Counter
from datetime import date
from hashlib import md5
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

import conteudo as c

RAIZ = Path(__file__).resolve().parents[1]
SAIDA = RAIZ / "docs"


def numero(v):
    """Escreve o número com vírgula decimal, sem zeros sobrando."""
    casas = 3 if v < 1 else 1
    texto = f"{v:.{casas}f}"
    return (texto if v < 1 else texto.removesuffix(".0")).replace(".", ",")


def principal():
    amb = Environment(loader=FileSystemLoader(RAIZ / "gerador" / "modelos"), autoescape=True,
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    amb.filters["numero"] = numero
    for p in c.PROJETOS:
        p["ficha"] = c.FICHAS[p["slug"]]
    usos = Counter(f for p in c.PROJETOS for f in p["ferramentas"])
    pilha = [(g, sorted(((f, usos.pop(f)) for f in fs), key=lambda x: (-x[1], x[0].lower()))) for g, fs in c.PILHA]
    assert not usos, f"tecnologias sem grupo em PILHA: {list(usos)}"
    tecnicas = {}
    for p in c.PROJETOS:
        for t in p["tecnicas"]:
            tecnicas.setdefault(t, []).append(p)
    tecnicas = dict(sorted(tecnicas.items(), key=lambda kv: (-len(kv[1]), kv[0])))
    marca = md5(b"".join(f.read_bytes() for f in sorted([*SAIDA.glob("css/*.css"), *SAIDA.glob("js/*.js")])))
    comum = dict(versao=marca.hexdigest()[:8], perfil=c.PERFIL, projetos=c.PROJETOS, por_slug={p["slug"]: p for p in c.PROJETOS},
                 destaques=c.DESTAQUES, reducao=c.REDUCAO, ia=c.IA, pilha=pilha, tecnicas=tecnicas, principios=c.PRINCIPIOS,
                 github=c.GITHUB, endereco=c.ENDERECO, ano=date.today().year)

    paginas = []

    def escrever(modelo, caminho, **extra):
        destino = SAIDA / caminho
        destino.parent.mkdir(parents=True, exist_ok=True)
        url = "/" + caminho.removesuffix("index.html")
        destino.write_text(amb.get_template(modelo).render(**comum, url=url, **extra), encoding="utf-8", newline="\n")
        if caminho != "404.html":
            paginas.append(url)

    shutil.rmtree(SAIDA / "projetos", ignore_errors=True)
    shutil.rmtree(SAIDA / "trajetoria", ignore_errors=True)
    shutil.rmtree(SAIDA / "inteligencia-artificial", ignore_errors=True)
    escrever("inicio.html", "index.html")
    escrever("projetos.html", "projetos/index.html")
    for i, p in enumerate(c.PROJETOS):
        escrever("projeto.html", f"projetos/{p['slug']}/index.html", p=p,
                 anterior=c.PROJETOS[i - 1], proximo=c.PROJETOS[(i + 1) % len(c.PROJETOS)])
    escrever("ia.html", "inteligencia-artificial/index.html")
    escrever("trajetoria.html", "trajetoria/index.html")
    escrever("publicacoes.html", "publicacoes/index.html")
    escrever("404.html", "404.html")

    urls = "".join(f"<url><loc>{c.ENDERECO}{u}</loc></url>" for u in paginas)
    (SAIDA / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (SAIDA / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {c.ENDERECO}/sitemap.xml\n", encoding="utf-8")
    (SAIDA / ".nojekyll").touch()
    cname = SAIDA / "CNAME"
    if c.DOMINIO:
        cname.write_text(c.DOMINIO + "\n", encoding="utf-8")
    elif cname.exists():
        cname.unlink()
    print(f"{len(paginas)} páginas geradas em {SAIDA}")


if __name__ == "__main__":
    principal()
