# CARLA RMMA pilot summary

This table reports RMMA results on CARLA-derived replay event rows. CARLA is used as a replay-trace generator; this is not a crash-rate validation or a legal responsibility determination.

| CARLA scenario | Events | Expected failure | Validity rate | Mean M_T | Mean M_S | Mean M_C | Mean M_E | Dominant margin | Top actor mode | Shared actors >=15% | Mean allocation |
|---|---:|---|---:|---:|---:|---:|---:|---|---|---:|---|
| cf_evidence_failure | 10 | control+evidence | 0.00 | 1.19 | 2.70 | -0.41 | -0.90 | control | ADS developer | 4.0 | ADS 34%, HMI 5%, Fleet 25%, OTA 15%, Infra 20% |
| cf_failure | 10 | control | 0.00 | 1.19 | 2.70 | -0.41 | 0.10 | control | ADS developer | 3.0 | ADS 50%, Fleet 25%, OTA 10%, Infra 15% |
| evidence_failure | 10 | evidence | 0.00 | 1.19 | 2.70 | 5.14 | -0.90 | evidence | Infrastructure provider | 4.0 | ADS 5%, HMI 15%, Fleet 25%, OTA 25%, Infra 30% |
| late_trigger_cf_failure | 10 | time+control | 0.00 | -8.73 | 2.70 | -1.74 | 0.10 | control | ADS developer | 3.0 | ADS 49%, Fleet 24%, OTA 11%, Infra 15% |
| late_trigger | 10 | time | 0.00 | -8.73 | 2.70 | 5.67 | 0.10 | time | ADS developer | 2.0 | ADS 45%, HMI 5%, Fleet 20%, OTA 15%, Infra 15% |
| time_awareness_evidence_failure | 10 | time+awareness+evidence | 0.00 | -8.73 | -1.50 | 5.67 | -0.90 | evidence | ADS developer | 5.0 | ADS 24%, HMI 15%, Fleet 21%, OTA 19%, Infra 21% |
| valid_handoff | 10 | none | 1.00 | 2.02 | 2.60 | 5.14 | 0.10 | none | none | 0.0 | none |
