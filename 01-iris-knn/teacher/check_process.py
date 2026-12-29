"""独立过程核对，不计入KNN排行榜。"""
import argparse
import json
from pathlib import Path
import numpy as np


def check_process(path):
    r = json.loads(Path(path).read_text(encoding="utf-8"))
    points = np.array([[1,1],[1,2],[2,1],[2,2],[2,3],[3,1],[3,2],
        [7,1],[7,2],[8,1],[8,2],[8,3],[9,1],[9,2],
        [4,7],[4,8],[5,6],[5,7],[5,8],[6,7],[6,8]], dtype=float)
    centers = points[[0,1,7]].copy()
    expected = []
    previous = None
    for _ in range(20):
        distances = np.array([[sum((p-c)**2) for c in centers] for p in points])
        groups = np.argmin(distances, axis=1)
        updated = np.array([points[groups == k].mean(axis=0) for k in range(3)])
        expected.append((groups.copy(), updated.copy(), float(sum(sum((p-updated[g])**2) for p,g in zip(points,groups)))))
        if np.array_equal(groups, previous):
            break
        centers, previous = updated, groups.copy()
    checks = {}
    for field, value in [("distance_E", ((points[4]-points[[0,1,7]])**2).sum(axis=1)),
                         ("center_1_first_update", expected[0][1][0])]:
        answer = np.asarray(r.get(field), dtype=float)
        checks[field] = bool(answer.shape == value.shape and np.isfinite(answer).all() and np.allclose(answer, value, atol=1e-8, rtol=0))
    history = r.get("history", [])
    checks["round_count"] = len(history) == len(expected)
    trace_ok = len(history) == len(expected)
    for step, (labels, means, inertia) in zip(history, expected):
        a = np.asarray(step.get("members"), dtype=float)
        b = np.asarray(step.get("updated"), dtype=float)
        z = step.get("sse")
        trace_ok &= bool(a.shape == (21,) and b.shape == (3,2) and np.array_equal(a, labels)
                         and np.isfinite(b).all() and np.allclose(b, means, atol=1e-8, rtol=0)
                         and isinstance(z, (float,int)) and not isinstance(z,bool) and np.isfinite(z)
                         and abs(z-inertia) < 1e-8)
    # 这里中心编号固定对应给定的A/B/H初始化；不是任意聚类编号比较。
    checks["assignment_update_sse"] = bool(trace_ok)
    return {"status": all(checks.values()), "checks": checks}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("record")
    try:
        result = check_process(p.parse_args().record)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        result = {"status": False, "msg": str(exc)}
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(0 if result["status"] else 1)
