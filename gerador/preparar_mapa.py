"""Extrai de contagem-domicilios a grade de São José dos Campos usada na abertura do site.

Uso: python gerador/preparar_mapa.py ../contagem-domicilios
Cada célula de 200 m vira um dígito de 0 (vazia) a 9 (300 domicílios ou mais), em escala logarítmica.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

origem = Path(sys.argv[1])
c = pd.read_parquet(origem / "modelos" / "celulas.parquet")
real_col, prev_col = "domicilios", "estimativa_2022"
c = c[c["municipio"].astype(str).isin(["3549904", "São José dos Campos"])]
print(len(c), c[real_col].sum(), c[prev_col].sum())
# recorte da área urbana, ao sul
c = c[c["iy"] <= c["iy"].min() + 104]
usadas = c[(c[real_col] > 0) | (c[prev_col] >= 1)]
x0, y1 = usadas["ix"].min(), usadas["iy"].max()
largura = int(usadas["ix"].max() - x0 + 1)
altura = int(y1 - usadas["iy"].min() + 1)


def grade(coluna):
    g = np.zeros((altura, largura), int)
    v = usadas[coluna].to_numpy(float)
    nivel = np.where(v < 1, 0, np.clip(1 + np.log(np.maximum(v, 1)) / np.log(300) * 8, 1, 9)).astype(int)
    g[(y1 - usadas["iy"]).to_numpy(), (usadas["ix"] - x0).to_numpy()] = nivel
    return "".join(map(str, g.ravel()))


destino = Path(__file__).resolve().parents[1] / "docs" / "js" / "mapa.json"
destino.write_text(json.dumps({"l": largura, "a": altura, "censo": grade(real_col), "modelo": grade(prev_col)}))
print(largura, altura, destino.stat().st_size)
