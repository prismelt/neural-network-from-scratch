# Breast cancer recurrence dataset

`breast_cancer.csv` is a cleaned, readable copy of the historical breast
cancer recurrence dataset in `breast-cancer.data`. The CSV has a header row;
the source's `?` markers are empty cells. No records were removed. There are
286 records, with 8 missing `node_caps` values and 1 missing
`breast_quad` value.

This dataset describes whether breast cancer recurred after treatment. It is
not a dataset for diagnosing cancer. Its category values are grouped ranges
and labels, not direct clinical measurements. It comes from the University
Medical Centre, Institute of Oncology, Ljubljana, Yugoslavia. The source
description asks users to cite:

> M. Zwitter and M. Soklic, Breast cancer data, University Medical Centre,
> Institute of Oncology, Ljubljana, Yugoslavia, supplied 11 July 1988.

The included source description does not state a data license.

Rebuild the cleaned file with `uv run python
scripts/prepare_breast_cancer_data.py` from the repository root.
