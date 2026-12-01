# Numbers in the paper, recomputed from results/milestone2

## Table 2. Single short requests at scale factor 1

| Worker type | Ready p50 (ms) | Ready p99 (ms, indicative) | Done p50 (ms) | Faults before ready + in query | p99 over 10,000 (ms) | Ready p50 at SF 0.1 (ms) |
|---|---|---|---|---|---|---|
| fresh | 16.25 | 18.43 | 16.85 | 1,258 + 34 | 22.411 (n=10,000) | 14.71 |
| generic clone | 1.28 | 1.64 | 2.26 | 223 + 197 | 2.025 (n=10,000) | 1.32 |
| selective clone | 1.32 | 1.71 | 2.24 | 233 + 195 | 1.769 (n=10,000) | 1.31 |
| prepared clone | 0.67 | 0.87 | 2.08 | 5 + 412 | 0.850 (n=10,000) | 0.67 |
| pooled clone | 0.10 | 0.36 | 0.72 | 1 + 51 | 0.334 (n=10,000) | 0.09 |
| warm process | 0.12 | 0.21 | 0.70 | 0 + 0 | 0.198 (n=10,000) | 0.12 |

## Pooled clone against warm process, interleaved runs of one session (done time, ms)

| Query | n | Pooled p50 | Warm p50 | 95% bootstrap interval of the difference |
|---|---|---|---|---|
| point | 60 | 0.67 | 0.74 | -0.14 to 0.01 |
| filter | 60 | 0.97 | 0.86 | 0.03 to 0.17 |
| count | 60 | 0.37 | 0.63 | -0.30 to -0.21 |

## Table 3. Share of requests ready within 1 ms of their scheduled arrival (%)

| Pool | Busiest hour | Quietest hour | Synthetic |
|---|---|---|---|
| no pool | 93.5 | 55.5 | 87.7 |
| fixed, 1 clone | 79.2 | 60.8 | 63.0 |
| fixed, 2 clones | 93.3 | 66.9 | 77.5 |
| fixed, 4 clones | 98.2 | 73.4 | 94.4 |
| fixed, 8 clones | 99.2 | 87.9 | 99.8 |
| fixed, 16 clones | 99.8 | 97.9 | 100.0 |
| fixed, 32 clones | 99.8 | 98.1 | 99.9 |
| rate rule | 98.0 | 67.4 | 98.2 |
| model policy | 99.6 | 93.9 | 97.1 |

## Sizing policies at their memory budget (avg_pool is the mean number of waiting clones)

| Trace | Policy | avg_pool | hits (%) | late hits (%) | p99 ready (ms) | simulator hits (%) |
|---|---|---|---|---|---|---|
| Busiest hour | no pool | 0.0 | 0.0 | 0.0 | 3.29 | 0.0 |
| Busiest hour | fixed, 1 clone | 0.0 | 81.9 | 12.2 | 3.55 | 82.2 |
| Busiest hour | fixed, 2 clones | 1.0 | 95.5 | 4.2 | 3.53 | 95.7 |
| Busiest hour | fixed, 4 clones | 3.0 | 98.5 | 1.5 | 2.98 | 98.6 |
| Busiest hour | fixed, 8 clones | 7.0 | 99.3 | 0.7 | 0.19 | 99.3 |
| Busiest hour | fixed, 16 clones | 15.0 | 100.0 | 0.0 | 0.15 | 100.0 |
| Busiest hour | fixed, 32 clones | 31.0 | 100.0 | 0.0 | 0.16 | 100.0 |
| Busiest hour | rate rule | 2.8 | 98.4 | 1.6 | 2.87 | 98.0 |
| Busiest hour | model policy | 10.5 | 99.6 | 0.3 | 0.16 | 99.7 |
| Quietest hour | no pool | 0.0 | 0.0 | 0.0 | 7.82 | 0.0 |
| Quietest hour | fixed, 1 clone | 0.0 | 58.3 | 21.9 | 9.15 | 57.8 |
| Quietest hour | fixed, 2 clones | 1.0 | 66.2 | 33.1 | 7.69 | 66.2 |
| Quietest hour | fixed, 4 clones | 3.0 | 73.9 | 26.1 | 7.35 | 73.7 |
| Quietest hour | fixed, 8 clones | 7.0 | 88.6 | 11.4 | 5.65 | 88.3 |
| Quietest hour | fixed, 16 clones | 15.0 | 100.0 | 0.0 | 1.76 | 100.0 |
| Quietest hour | fixed, 32 clones | 31.0 | 100.0 | 0.0 | 1.39 | 100.0 |
| Quietest hour | rate rule | 1.0 | 66.0 | 31.5 | 8.29 | 58.3 |
| Quietest hour | model policy | 14.2 | 95.1 | 3.5 | 4.29 | 98.8 |
| Synthetic | no pool | 0.0 | 0.0 | 0.0 | 2.48 | 0.0 |
| Synthetic | fixed, 1 clone | 0.0 | 67.3 | 22.7 | 3.02 | 67.0 |
| Synthetic | fixed, 2 clones | 1.0 | 87.2 | 12.7 | 3.03 | 89.4 |
| Synthetic | fixed, 4 clones | 3.0 | 98.3 | 1.7 | 1.98 | 98.9 |
| Synthetic | fixed, 8 clones | 7.0 | 100.0 | 0.0 | 0.14 | 100.0 |
| Synthetic | fixed, 16 clones | 15.0 | 100.0 | 0.0 | 0.12 | 100.0 |
| Synthetic | fixed, 32 clones | 31.0 | 100.0 | 0.0 | 0.13 | 100.0 |
| Synthetic | rate rule | 6.9 | 98.6 | 1.1 | 1.51 | 100.0 |
| Synthetic | model policy | 6.3 | 97.4 | 1.8 | 1.71 | 99.9 |

## Simulator checks

- Busiest hour, one clone: measured hits 81.9%, simulator with the fork time (0.46 ms) 82.2%, simulator with fork plus warm-up (2.2 ms) 39.9%.
- Quietest hour predicted with the busiest hour's fork time (predicted vs measured hits): K=1: 58.3 vs 58.3, K=2: 66.4 vs 66.2, K=4: 74.4 vs 73.9, K=8: 88.8 vs 88.6.

## Activation after long waits in the pool (quietest hour)

A full pool hands out its oldest clone, so the clone used by request i was made about when request i-K was served. The wait is approximated by the time between those two requests.

| K | wait | n | ready p50 (ms) | ready p99 (ms) |
|---|---|---|---|---|
| 16 | 0.1 to 1 s | 76 | 0.096 | 2.02 |
| 16 | 1 to 5 s | 321 | 0.073 | 0.41 |
| 16 | under 0.1 s | 16 | 0.060 | 1.39 |
| 32 | 1 to 5 s | 353 | 0.079 | 0.48 |
| 32 | 0.1 to 1 s | 25 | 0.154 | 2.00 |
| 32 | 5 s or more | 19 | 0.074 | 0.51 |

