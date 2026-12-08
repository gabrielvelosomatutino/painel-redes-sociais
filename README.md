# Painel de desempenho em redes sociais

Painel interativo que mostra como uma instituição pública fictícia, o **Instituto Horizonte**, se saiu no Instagram, no Facebook e no LinkedIn entre janeiro e novembro de 2026.

**[Abrir o painel](https://gabrielvelosomatutino.github.io/painel-redes-sociais/)**

> Os dados são simulados. Trabalho com relatórios de redes sociais para clientes institucionais e não posso publicar dados reais, então montei uma base fictícia que reproduz os padrões que encontro no dia a dia.

## O problema

Todo mês, quem cuida das redes de uma instituição precisa responder às mesmas perguntas: onde está o alcance, que tipo de conteúdo gera conversa e o que vale repetir no mês seguinte. Os números ficam espalhados em cada plataforma e cada uma mede de um jeito.

## O que o painel faz

* Junta as três redes numa base só, com as mesmas métricas
* Filtra por rede e por período
* Compara formatos pela taxa de engajamento e pelos salvamentos a cada mil pessoas alcançadas
* Mostra quais temas e horários rendem mais
* Lista as publicações com mais interações

## O que os dados mostram

1. **Instagram concentra cerca de dois terços do alcance** e tem a maior taxa de engajamento. O Facebook tem a maior base de seguidores, mas é onde as pessoas menos interagem.
2. **Reels levam o conteúdo mais longe, carrosséis fazem as pessoas guardarem.** No Instagram, o carrossel teve mais de três vezes os salvamentos por mil alcançados do Reels.
3. **Bastidores engajam quase o dobro de posts institucionais.**
4. **O LinkedIn foi a rede que mais cresceu**, com cerca de 40% a mais de seguidores, e a semana do evento anual em agosto puxou o maior pico de alcance.

## Como foi feito

| Etapa | Ferramenta |
|---|---|
| Geração da base simulada | Python (`gerar_dados.py`) |
| Base | CSV em `dados/` |
| Painel | HTML, CSS e Chart.js, publicado no GitHub Pages |

A base é gerada com semente fixa, então sempre sai igual. O script define regras parecidas com o que se vê em perfis reais: Reels com mais alcance, carrossel com mais salvamentos, LinkedIn com alcance menor e engajamento alto, crescimento de seguidores mês a mês e um pico na semana de evento.

### Métricas

* **Taxa de engajamento**: curtidas, comentários, compartilhamentos e salvamentos, divididos pelo alcance
* **Salvamentos por mil**: salvamentos a cada mil pessoas alcançadas, um bom sinal de conteúdo útil

## Rodar localmente

```bash
python gerar_dados.py
python -m http.server
```

Depois abra `http://localhost:8000`.

---

Feito por [Gabriel Veloso](https://gabrielvelosomatutino.github.io/) · [LinkedIn](https://www.linkedin.com/in/gabriel-veloso-m/)
