# RMMA replay validation summary

Master seed: `364464`
Seeds: `10`
Events per seed: `100`

The suite contains 1,000 synthetic replay events across 10 seeds. Each seed contains 20 valid handoffs, 40 single-channel failures, and 40 mixed-failure cases. Small measurement noise is added to Delta t, tau_SAT, M_C reconstruction, and E before RMMA is evaluated. These are functional test cells, not empirical crash-rate samples.

| Variant | False-valid rate | Channel recall | Top-actor accuracy | Mixed shared allocation | Stable top actor | Validity flip under sweep |
|---|---:|---:|---:|---:|---:|---:|
| RMMA baseline | 0.8 +/- 0.9% | 99.2 +/- 0.9% | 98.6 +/- 1.5% | 82.0 +/- 7.3% | 72.2 +/- 4.8% | 16.8 +/- 2.1% |
| median latency | 12.4 +/- 0.4% | 87.5 +/- 0.0% | 86.8 +/- 1.1% | 50.0 +/- 0.0% | 90.3 +/- 3.3% | 10.7 +/- 2.9% |
| average fusion | 83.1 +/- 2.6% | 16.9 +/- 2.6% | 16.9 +/- 2.6% | 29.8 +/- 4.6% | 96.4 +/- 6.3% | 17.4 +/- 2.5% |
| no evidence margin | 13.2 +/- 0.9% | 86.8 +/- 0.9% | 86.8 +/- 0.9% | 62.3 +/- 4.8% | 88.3 +/- 2.3% | 15.7 +/- 2.7% |
| no timing-interface slack | 7.6 +/- 1.9% | 92.4 +/- 1.9% | 91.6 +/- 2.5% | 68.0 +/- 5.2% | 74.0 +/- 4.1% | 21.3 +/- 1.6% |
| post-hoc weights | 0.8 +/- 0.9% | 99.2 +/- 0.9% | 27.6 +/- 4.9% | 28.2 +/- 5.7% | 69.5 +/- 4.5% | 16.8 +/- 2.1% |
