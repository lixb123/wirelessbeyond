# WirelessBeyond

This release contains seven derived evaluation tables and the Python code for Figures 1–3 of *WirelessBeyond: Deadline-Aware Progressive Reporting for Multi-Receiver Wi-Fi Sensing*.

The study replays 13,822 recorded Widar3.0 gesture trials in three rooms. Network arrivals, link states, service times and deadlines are simulated. The main-room comparison covers 10,087 trials from nine participants. The remaining rooms contain 1,498 and 2,237 trials from two and three participants, respectively.

## Reproduce the three figures

Download [version v1.0.0](https://github.com/lixb123/wirelessbeyond/releases/tag/v1.0.0) and extract the archive. Run these commands in the directory containing figure_revision.py. A fresh Python environment is recommended. The tested environment uses Python 3.14.6 with the package versions in requirements.txt.

~~~sh
python -m pip install -r requirements.txt
python -B verify_tables.py
python -B figure_revision.py
~~~

The script writes editable SVG, vector PDF and 1200 dpi PNG files to figures/ and records input and output hashes in figure_revision_manifest.json. Fonts and library versions can affect image hashes.

| Manuscript figure | Output stem | Comparison | Input tables |
|---|---|---|---|
| 1 | load | On-time correctness and service cost at five loads | summary.csv |
| 2 | paired | Value minus Simple, paired by participant | people.csv |
| 3 | cap | Save minus BestGap under the same service allowance | cap_people.csv |

The figure manifest also reads cap_summary.csv, which reports the room-level values for Table 1. See the [data dictionary](tables/README.md) for units, aggregation, replay seeds and the remaining tables. The scripts verify the published summaries and rebuild the plots. Training a recognizer and simulating additional links are outside the scope of this release.

## Citation and access

- **Software.** Xiaobao Li, Linxue Zhu, Jinlong Liu, Xu Liu and Hebin Wang. [WirelessBeyond plotting code for deadline-aware Wi-Fi sensing](https://github.com/lixb123/wirelessbeyond/releases/tag/v1.0.0). GitHub, v1.0.0.
- **Derived data.** Xiaobao Li, Linxue Zhu, Jinlong Liu, Xu Liu and Hebin Wang. [WirelessBeyond derived replay tables for multi-receiver Wi-Fi sensing](https://github.com/lixb123/wirelessbeyond/tree/v1.0.0/tables). GitHub, v1.0.0.
- **Source data.** The [Widar 3.0 recordings](https://doi.org/10.21227/7znf-qp86) are distributed by the dataset providers under their own access terms. See the [data notice](DATA_NOTICE.md).
