"""平台A/B评分入口；读取submission.zip，写score.json。"""
import io
import json
import os
import stat
import zipfile
from pathlib import Path

from score_classification import read_rows

EXPECTED = {"submission_val.csv": "label_val.csv", "submission_test.csv": "label_test.csv"}
MAX_BYTES = 1024 * 1024


def score_zip(submission, answer_root):
    root = Path(answer_root)
    if (root / "metrics").is_dir():
        root = root / "metrics"
    scores = {}
    with zipfile.ZipFile(submission) as archive:
        members = archive.infolist()
        if len(members) != 2 or {m.filename for m in members} != set(EXPECTED):
            raise ValueError("ZIP根目录必须且只能含两个约定CSV")
        if sum(m.file_size for m in members) > MAX_BYTES:
            raise ValueError("本题提交过大")
        for member in members:
            mode = member.external_attr >> 16
            if member.is_dir() or member.flag_bits & 1 or stat.S_ISLNK(mode):
                raise ValueError("拒绝目录、加密成员和符号链接")
            # 不解压到文件系统；有界读取，防止无限展开。
            with archive.open(member) as stream:
                content = stream.read(MAX_BYTES + 1)
            if len(content) > MAX_BYTES:
                raise ValueError("单文件过大")
            import csv
            reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig")))
            if reader.fieldnames != ["sample_id", "prediction"]:
                raise ValueError("预测CSV列名或顺序不符")
            predictions = {}
            from score_classification import CLASSES
            for row in reader:
                if None in row or None in row.values():
                    raise ValueError("CSV列数不符")
                key, value = row["sample_id"], row["prediction"]
                if not key or key != key.strip() or key in predictions or value not in CLASSES:
                    raise ValueError("非法ID、重复ID或非法类别")
                predictions[key] = value
            truth = read_rows(root / EXPECTED[member.filename], "species")
            if predictions.keys() != truth.keys():
                raise ValueError("提交ID集合与应交集合不一致")
            scores["public_a" if member.filename == "submission_val.csv" else "private_b"] = (
                sum(predictions[k] == truth[k] for k in truth) / len(truth)
            )
    return scores


if __name__ == "__main__":
    try:
        result = {"status": True, "score": score_zip(
            os.environ.get("SUBMISSION_PATH", "submission.zip"), os.environ["ANSWER_PATH"]
        ), "msg": "Success!"}
        code = 0
    except (ValueError, OSError, KeyError, UnicodeError, zipfile.BadZipFile, RuntimeError) as exc:
        result = {"status": False, "msg": str(exc)}
        code = 1
    Path("score.json").write_text(json.dumps(result, ensure_ascii=False, allow_nan=False), encoding="utf-8")
    raise SystemExit(code)
