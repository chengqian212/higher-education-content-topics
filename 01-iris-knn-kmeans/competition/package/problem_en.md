# Let Neighbors Identify Flowers: An Iris Classification Classroom Exercise

You receive iris records with known species. Each record contains sepal length, sepal width, petal length and petal width in centimeters. Predict the species of new flowers and explain the neighbors behind one prediction. This exercise accompanies an approximately 80-minute introduction to KNN and KMeans for students who know Python but have not studied machine learning.

## Data and permitted information

Public data consists of 90 training records in `train.csv` and 30 labeled validation records in `validation.csv`. The baseline fits its scaler and KNN on the 90 training records. Use validation data to compare settings. Do not use IDs as features, external data or externally obtained test species. Iris is public; this is a classroom exercise, not a claim that test answers cannot be looked up.

The original 30 test records are divided into A and B, 15 records each, including five per species in each board. Inputs are `test/val.csv` and `test/test.csv`. The A-board val file is distinct from the public validation set. The original textbook split is retained rather than reshuffling all 150 records.

Use only `sepal_length_cm`, `sepal_width_cm`, `petal_length_cm` and `petal_width_cm`. Valid species names are exactly `setosa`, `versicolor` and `virginica`. `sample_id` is the unique identifier used to match records.

## Submission

In platform-run mode, submit a Notebook that creates `submission.zip` in its current working directory. The ZIP root must contain exactly `submission_val.csv` and `submission_test.csv`, corresponding to A and B. Each CSV must have exactly the columns `sample_id,prediction` in that order, cover all corresponding IDs, and omit the dataframe index. Example predictions are placeholders, not answers.

## Evaluation

Match predictions by ID and calculate Accuracy separately for A and B: correct predictions divided by 15 required records, ranging from 0 to 1, higher is better. Row order does not affect scores. Missing or extra rows, duplicate or unknown IDs, invalid classes, empty values, wrong columns and invalid ZIP structures are rejected. With only 15 records per board, one error changes a score by approximately 6.67 percentage points; small ranking differences do not establish general model superiority. Submission limits, schedule and score visibility follow the actual competition configuration.

KMeans is excluded from this leaderboard. Assignments, mean-center updates and squared-distance sums for the fixed 21-point example are checked separately in the lesson and instructor scripts. Do not compare cluster IDs directly with species codes as classification accuracy. Written explanations are learning records, without subjective argumentation points.

## Resources and sources

Offline HTML resources are in public `train/public/`. The complete task-based lesson, main Notebook and instructor process instructions are delivered separately. Embedded scripts require testing in the actual student interface; standalone HTML is a fallback. Dependencies must be prepared in advance; no installation or download is required during execution.

This exercise reuses sections 1.3 and 2.3 of the local textbook package. Dataset source: [Fisher, R. (1936). Iris. UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris), DOI:10.24432/C56C76. The UCI page specifies CC BY 4.0. Textbook IDs and data version are retained.

<!-- dataset-statistics:start -->
Samples: train 120; A 15; B 15; evaluation 30; total 150. Labels and auxiliary tables are excluded.
<!-- dataset-statistics:end -->
