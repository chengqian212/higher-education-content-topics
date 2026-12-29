# 数据字典 / Data dictionary

<!-- dataset-statistics:start -->
样本数：训练 120；A 榜 15；B 榜 15；评测合计 30；总计 150。标签表和辅助表不重复计入样本。
<!-- dataset-statistics:end -->

<!-- dataset-statistics:start -->
Samples: train 120; A 15; B 15; evaluation 30; total 150. Labels and auxiliary tables are excluded.
<!-- dataset-statistics:end -->

CSV 数据行与样本数分列；按 sample_key 去重的长表，其数据行数可多于样本数。
CSV records and samples are separate; sample_key counts distinct keys across each split.

| 文件 / File | 角色 / Role | 切分 / Split | 数据行 / Rows | 样本 / Samples | 列 / Columns |
|---|---|---|---:|---:|---|
| metrics/label_test.csv | labels | private_b | 15 | 0 | sample_id, species |
| metrics/label_val.csv | labels | public_a | 15 | 0 | sample_id, species |
| test/submission_test_example.csv | auxiliary | — | 15 | 0 | sample_id, prediction |
| test/submission_val_example.csv | auxiliary | — | 15 | 0 | sample_id, prediction |
| test/test.csv | samples | private_b | 15 | 15 | sample_id, sepal_length_cm, sepal_width_cm, petal_length_cm, petal_width_cm |
| test/val.csv | samples | public_a | 15 | 15 | sample_id, sepal_length_cm, sepal_width_cm, petal_length_cm, petal_width_cm |
| train/train.csv | samples | train | 90 | 90 | sample_id, sepal_length_cm, sepal_width_cm, petal_length_cm, petal_width_cm, species |
| train/validation.csv | samples | train | 30 | 30 | sample_id, sepal_length_cm, sepal_width_cm, petal_length_cm, petal_width_cm, species |
