<p align="center"><img src="assets/demo.gif" alt="ARA 2030 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2030 logo" width="120"></p>

# ARA 2030 — Simulador de Flota de Robotaxis

**Despacho, kilómetros vacíos y cola de carga — simulados viaje a viaje, sin conexión.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2030/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 2030 despacha robotaxis de forma voraz en una cuadrícula en kilómetros: el vehículo más cercano con batería suficiente gana cada viaje, las posiciones y la carga se actualizan viaje a viaje, e informa la proporción de kilómetros vacíos, una estimación de espera y los vehículos enviados a cargar.

- Cálculo real del dominio a partir de tu escenario JSON — sin matemáticas de fachada
- Panel oscuro premium único (vidrio, neón puntual, números grandes) hecho para este agente
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinística sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 2030](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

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

## Ejemplo de entrada

Consulta [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2030","porta":20300}` |
| GET | `/api/demo` | resumen de la demo determinística |
| POST | `/api/simulate` | ejecuta tu escenario JSON |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Límites honestos: simulación local en cuadrícula simplificada, con despachador voraz y consumo fijo de energía. No opera vehículos y no sustituye la ingeniería de flotas, la validación de seguridad ni a la autoridad de transporte.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
