# WirelessBeyond derived replay tables for multi-receiver Wi-Fi sensing

Version v1.0.0 accompanies the [figure code and release](../README.md). These are outputs of an offline replay. A service attempt consumes time for the request, data and feedback or timeout. In the main condition, each full packet transaction takes 14 byte-times.

## Table index

| File | Rows | Unit and use |
|---|---:|---|
| [summary.csv](summary.csv) | 211 | First-stage room means by scenario and policy |
| [people.csv](people.csv) | 1,509 | First-stage participant means |
| [second_summary.csv](second_summary.csv) | 82 | Room means for policies with delivery history |
| [cap_summary.csv](cap_summary.csv) | 27 | Room means with a shared service allowance |
| [cap_people.csv](cap_people.csv) | 126 | Participant means with the allowance |
| [contrasts.csv](contrasts.csv) | 21 | First-stage paired comparisons |
| [followup.csv](followup.csv) | 11 | History and allowance comparisons |

## Reading the tables

Read scenario, room and policy together. Participant rows add the pseudonymous user index. The labels light, normal, main, heavy and overload correspond to nominal loads of 0.60, 0.90, 1.20, 1.65 and 2.10. Under the fixed allowance, each arrival adds 26 byte-times to a shared balance capped at 52. The three branches use separate test seeds. The first stage uses 800–819 for main and 800–807 for the other load and sensitivity scenarios. The history stage uses 1100–1119 for main and 1100–1105 for sensitivity runs. The fixed allowance uses 1500–1519.

Compute each metric within a replay, average across available folds, encoding seeds and network seeds for a participant, then give participants equal weight in the room mean. Counts may therefore be fractional. Simulation repeats do not increase the number of participants. The study reuses participants observed in exploratory runs.

- **n, correct, decisions** give arrival, timely correct decision and decision counts. **acc** and **coverage** divide timely correct decisions and all decisions by all arrivals, respectively, on a 0–100 scale. **f1** gives macro F1 on that scale, counting a missed decision as a false negative.
- **busy**, **data** and **overhead** give total, data and control byte-times per arrival. **attempts** and **fail** count attempts and failed attempts per arrival. **util** gives the percentage of service time occupied over the replay horizon.
- **latency** and **p95** are the mean and 95th percentile of decision delay among tasks receiving a decision, in units of a full packet transaction. Percentiles are computed within runs and then averaged. A byte-time is a simulated service unit.
- **one**, **two** and **three** give percentages of arrivals with the specified number of receiver reports. **early** counts decisions before the deadline as a percentage of arrivals. **base**, **full**, **refine** and **extra** count base, full, refinement and already-started task transmission attempts per 100 arrivals. These counts can exceed 100.
- In **summary.csv**, **sd** is the sample standard deviation of participant accuracy. In **contrasts.csv**, it is the standard deviation of paired differences. In **followup.csv**, it is the standard deviation of participant accuracy for the listed method.
- **delta** is the mean paired difference in percentage points, computed as a minus b or method minus ref. **low/high** and **lo/hi** are participant-bootstrap 95% bounds. **wins** and **positive** count positive differences. **costpct** and **cost_pct** are relative changes in service cost in percent. **p** is the two-sided sign-flip probability. **holm** gives the adjusted value. The primary comparison stands alone. The remaining 20 first-stage comparisons and 11 follow-up comparisons form separate families.

In Room 1 at load 1.2, Wait3 and Deadline use the same transmission schedule and differ in the decision rule. Cut, Mid and Prefix use two feature bytes. Mid uses interval midpoints and Prefix uses training-set conditional means. The program verify_tables.py checks these comparisons and the fixed-allowance differences.
