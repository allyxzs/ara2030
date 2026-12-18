<p align="center"><img src="assets/demo.gif" alt="ARA 2030 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2030 logo" width="120"></p>

# ARA 2030 — Simulador de Frota de Robotáxis

**Despacho, quilômetros vazios e fila de recarga — simulados viagem a viagem, offline.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2030/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 2030 despacha robotáxis de forma gulosa numa grade em quilômetros: o veículo mais próximo com bateria suficiente vence cada viagem, posições e carga se atualizam viagem a viagem, e ele reporta a parcela de quilômetros vazios, uma estimativa de espera e veículos enviados para recarregar.

- Cálculo real do domínio a partir do seu cenário JSON — sem matemática de fachada
- Dashboard escuro premium único (vidro, neon pontual, números grandes) feito para este agent
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 2030](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Python, standard library only — zero dependencies.

```bash
./bin/ara2030 demo
./bin/ara2030 simulate exemplo/fleet.json
./bin/ara2030 grafico assets/grafico.svg
./bin/ara2030 serve   # http://127.0.0.1:20300
make check
```

## Demo determinística

```text
ARA 2030 — Robotaxi Fleet Simulator (demo, 2026-12-18)
- Trip T5 · RT-03              score  51.00  watch    empty 5.0 km + loaded 5.0 km · wait proxy 10.0 min · battery after 18%
- Trip T1 · RT-01              score  82.00  good     empty 2.0 km + loaded 8.0 km · wait proxy 4.0 min · battery after 74%
- Trip T2 · RT-04              score  85.00  good     empty 2.0 km + loaded 10.0 km · wait proxy 4.0 min · battery after 78%
- Trip T4 · RT-01              score  87.14  good     empty 1.0 km + loaded 6.0 km · wait proxy 2.0 min · battery after 66%
- Trip T6 · RT-01              score  88.75  good     empty 1.0 km + loaded 7.0 km · wait proxy 2.0 min · battery after 56%
- Trip T3 · RT-03              score  90.00  good     empty 1.0 km + loaded 8.0 km · wait proxy 2.0 min · battery after 30%
metrics: trips_served=6.00 · empty_km=12.00 · loaded_km=44.00 · empty_share_pct=21.43 · avg_wait_proxy_min=4.00 · vehicles_to_charge=1.00
note: 1 vehicle(s) below charge threshold for 2 charger(s): RT-03
note: Greedy nearest-vehicle dispatch on a Manhattan grid; energy use is a fixed scenario constant.
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2030","porta":20300}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/simulate` | rode seu cenário JSON |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Limites honestos: simulação local em grade simplificada, com despachante guloso e consumo fixo de energia. Não opera veículos e não substitui engenharia de frotas, validação de segurança nem o órgão de transporte.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
