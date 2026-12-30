# Site pessoal de César Macieira

Endereço: https://cesarmacieira.github.io

O site mostra projetos de ciência de dados com aplicativo, código e relatório abertos.

## Como editar

Todo o texto está em [`gerador/conteudo.py`](gerador/conteudo.py): perfil, trajetória e projetos. A página Trajetória só aparece quando há conteúdo nela. Depois de editar:

```bash
pip install jinja2
python gerador/gerar.py
python -m http.server -d docs 8000
```

O último comando abre o site em http://localhost:8000. Para publicar, envie a pasta `docs/` ao GitHub.

## Organização

| Pasta | Conteúdo |
|---|---|
| `gerador/` | Texto, modelos das páginas e programa que gera o site |
| `docs/` | Site pronto, servido pelo GitHub Pages |
| `docs/img/apps/` | Telas dos aplicativos |

## Domínio próprio

Em `gerador/conteudo.py`, preencha `DOMINIO`, troque `ENDERECO` e gere o site de novo. Depois, aponte o domínio para o GitHub Pages no provedor.

## Fonte do mapa da abertura

Domicílios do Censo 2022 (IBGE) e estimativas do projeto [contagem-domicilios](https://github.com/cesarmacieira/contagem-domicilios), feitas com dados do Google Open Buildings, da BDGD (ANEEL) e do IBGE. A grade em `docs/js/mapa.json` é distribuída sob a licença ODbL 1.0.
