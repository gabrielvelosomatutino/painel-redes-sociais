"""
Gera a base simulada de publicações de uma instituição fictícia
(Instituto Horizonte) no Instagram, Facebook e LinkedIn,
de janeiro a novembro de 2026.

Os números são fictícios, mas seguem padrões comuns em perfis
institucionais: Reels alcançam mais gente, carrosséis geram mais
salvamentos, LinkedIn tem alcance menor e público mais qualificado,
e há picos em datas de evento.

Uso:
    python gerar_dados.py
Saída:
    dados/publicacoes.csv
    dados/seguidores.csv
"""

import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

random.seed(2026)

INICIO = date(2026, 1, 1)
FIM = date(2026, 11, 30)

REDES = {
    # rede: (posts por semana, alcance base, seguidores iniciais, crescimento mensal)
    "Instagram": (4, 5200, 48000, 0.021),
    "Facebook": (3, 2600, 61000, 0.004),
    "LinkedIn": (2, 1900, 15500, 0.032),
}

FORMATOS = {
    "Instagram": {"Reels": 0.40, "Carrossel": 0.35, "Imagem": 0.25},
    "Facebook": {"Vídeo": 0.30, "Imagem": 0.45, "Link": 0.25},
    "LinkedIn": {"Carrossel": 0.35, "Imagem": 0.35, "Artigo": 0.30},
}

# multiplicador de alcance, multiplicador de engajamento, peso de salvamento
EFEITO_FORMATO = {
    "Reels": (1.9, 1.15, 0.6),
    "Vídeo": (1.5, 1.0, 0.3),
    "Carrossel": (1.1, 1.35, 1.8),
    "Imagem": (0.8, 0.9, 0.5),
    "Link": (0.6, 0.55, 0.2),
    "Artigo": (0.9, 1.1, 1.2),
}

TEMAS = {
    "Serviços ao público": (1.10, 1.05),
    "Eventos": (1.25, 1.20),
    "Bastidores": (0.95, 1.30),
    "Utilidade pública": (1.30, 1.10),
    "Institucional": (0.75, 0.70),
    "Datas comemorativas": (0.90, 0.85),
}

# semana do evento anual (pico de alcance)
EVENTO = (date(2026, 8, 24), date(2026, 8, 30))

HORARIOS = [8, 9, 11, 12, 13, 17, 18, 19, 20]


def escolher(pesos):
    itens = list(pesos.keys())
    return random.choices(itens, weights=list(pesos.values()), k=1)[0]


def gerar():
    publicacoes = []
    seguidores = []
    pid = 1

    for rede, (por_semana, alcance_base, seg_ini, cresc) in REDES.items():
        dia = INICIO
        seg = seg_ini
        mes_atual = None
        while dia <= FIM:
            if dia.month != mes_atual:
                mes_atual = dia.month
                ganho = seg * cresc * random.uniform(0.7, 1.3)
                if dia.month == 8:
                    ganho *= 1.8
                seg = int(seg + ganho)
                seguidores.append({
                    "mes": dia.strftime("%Y-%m"),
                    "rede": rede,
                    "seguidores": seg,
                })

            prob_dia = por_semana / 7
            if dia.weekday() >= 5:
                prob_dia *= 0.4
            if random.random() < prob_dia:
                formato = escolher(FORMATOS[rede])
                tema = random.choice(list(TEMAS))
                hora = random.choice(HORARIOS)
                m_alc, m_eng, peso_salv = EFEITO_FORMATO[formato]
                t_alc, t_eng = TEMAS[tema]

                alcance = alcance_base * m_alc * t_alc
                alcance *= (seg / seg_ini) ** 0.8
                if EVENTO[0] <= dia <= EVENTO[1]:
                    alcance *= 2.4
                if 18 <= hora <= 20:
                    alcance *= 1.15
                alcance *= random.lognormvariate(0, 0.35)
                alcance = int(alcance)

                taxa = {"Instagram": 0.052, "Facebook": 0.021, "LinkedIn": 0.038}[rede]
                taxa *= m_eng * t_eng * random.uniform(0.75, 1.25)
                interacoes = alcance * taxa
                curtidas = int(interacoes * 0.74)
                comentarios = int(interacoes * 0.07)
                compart = int(interacoes * 0.09)
                salvamentos = int(interacoes * 0.10 * peso_salv)
                cliques = int(alcance * random.uniform(0.004, 0.012) * (3 if formato in ("Link", "Artigo") else 1))

                publicacoes.append({
                    "id": f"P{pid:04d}",
                    "data": dia.isoformat(),
                    "hora": f"{hora:02d}:00",
                    "rede": rede,
                    "formato": formato,
                    "tema": tema,
                    "alcance": alcance,
                    "impressoes": int(alcance * random.uniform(1.15, 1.45)),
                    "curtidas": curtidas,
                    "comentarios": comentarios,
                    "compartilhamentos": compart,
                    "salvamentos": salvamentos,
                    "cliques_link": cliques,
                })
                pid += 1
            dia += timedelta(days=1)

    publicacoes.sort(key=lambda p: (p["data"], p["hora"]))
    return publicacoes, seguidores


def salvar(linhas, caminho):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)


if __name__ == "__main__":
    pubs, segs = gerar()
    base = Path(__file__).parent / "dados"
    salvar(pubs, base / "publicacoes.csv")
    salvar(segs, base / "seguidores.csv")
    print(f"{len(pubs)} publicações e {len(segs)} registros de seguidores gerados.")
