# CARLA Experiment Archives

V1 and V2 are retained only as compressed data snapshots. Their duplicated
scripts, reports, figures, and documentation were removed after V3 became the
canonical experiment.

| Archive | Contents | SHA-1 |
|---|---|---|
| `carla_v1_data.tar.gz` | V1 event rows, results, summary, and raw trace logs | `635ae52cd42daa1bc5e9dc0462d5b3d83f746665` |
| `carla_v2_data.tar.gz` | V2 event rows, results, summary, and raw trace logs | `7de2b68c86b90c57d192d696f041b23bcbd06a84` |

Extract an archive from the repository root:

```bash
mkdir -p /tmp/carla_v1_archive
tar -xzf experiments/archive/carla_v1_data.tar.gz -C /tmp/carla_v1_archive
```

The active and reproducible experiment is `experiments/carla_v3/`.

