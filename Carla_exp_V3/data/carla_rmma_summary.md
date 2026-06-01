# CARLA RMMA pilot summary

This table reports RMMA results on CARLA-derived replay event rows. CARLA is used as a replay-trace generator; this is not a crash-rate validation or a legal responsibility determination.

| CARLA scenario | Events | Expected failure | Validity rate | Mean M_T | Mean M_S | Mean M_C | Mean M_E | Dominant margin | Top actor mode | Shared actors >=15% | Mean allocation |
|---|---:|---|---:|---:|---:|---:|---:|---|---|---:|---|
| cf_evidence_failure | 10 | control+evidence | 0.00 | 1.30 | 2.63 | -0.41 | -0.89 | control | ADS developer | 3.6 | ADS 34%, HMI 5%, Fleet 25%, OTA 15%, Infra 20% |
| cf_failure | 10 | control | 0.00 | 1.25 | 2.63 | -0.39 | 0.07 | control | ADS developer | 2.8 | ADS 50%, Fleet 25%, OTA 10%, Infra 15% |
| evidence_failure | 10 | evidence | 0.00 | 1.21 | 2.80 | 5.14 | -0.89 | evidence | Infrastructure provider | 4.0 | ADS 5%, HMI 15%, Fleet 25%, OTA 25%, Infra 30% |
| late_trigger_cf_failure | 10 | time+control | 0.00 | -8.85 | 2.69 | -1.95 | 0.07 | control | ADS developer | 2.7 | ADS 49%, Fleet 24%, OTA 11%, Infra 15% |
| late_trigger | 10 | time | 0.00 | -8.87 | 2.74 | 5.69 | 0.07 | time | ADS developer | 4.0 | ADS 45%, HMI 5%, Fleet 20%, OTA 15%, Infra 15% |
| obstacle_late_trigger | 10 | time | 0.00 | -8.60 | 2.69 | 5.68 | 0.07 | time | ADS developer | 3.4 | ADS 45%, HMI 5%, Fleet 20%, OTA 15%, Infra 15% |
| time_awareness_evidence_failure | 10 | time+awareness+evidence | 0.00 | -8.65 | -0.99 | 5.68 | -0.90 | evidence | ADS developer | 4.0 | ADS 24%, HMI 14%, Fleet 22%, OTA 19%, Infra 22% |
| valid_handoff | 10 | none | 1.00 | 2.15 | 2.48 | 5.14 | 0.07 | none | none | 0.0 | none |
