"""本地课堂分类评分：按ID匹配，严格验证CSV。只使用Python标准库。"""
import argparse
import csv
import json
from pathlib import Path

CLASSES = {"setosa", "versicolor", "virginica"}


def read_rows(path, value_column):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["sample_id", value_column]:
            raise ValueError(f"列必须依次为 sample_id,{value_column}")
        result = {}
        for row in reader:
            if None in row or None in row.values():
                raise ValueError("CSV列数不符")
            key, value = row["sample_id"], row[value_column]
            if not key or key != key.strip():
                raise ValueError("ID为空或含首尾空格")
            if key in result:
                raise ValueError("重复ID")
            if value not in CLASSES:
                raise ValueError("未知类别或空值")
            result[key] = value
    if not result:
        raise ValueError("提交不能为空")
    return result


def grade(prediction_path, label_path):
    prediction = read_rows(prediction_path, "prediction")
    truth = read_rows(label_path, "species")
    if prediction.keys() != truth.keys():
        raise ValueError("提交ID集合与应交ID集合不一致")
    correct = sum(prediction[key] == truth[key] for key in truth)
    return {"correct": correct, "total": len(truth), "accuracy": correct / len(truth)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submission")
    parser.add_argument("--labels", default=str(Path(__file__).parent / "test_labels.csv"))
    args = parser.parse_args()
    try:
        print(json.dumps({"status": True, **grade(args.submission, args.labels)}, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        print(json.dumps({"status": False, "msg": str(exc)}, ensure_ascii=False))
        raise SystemExit(1)
