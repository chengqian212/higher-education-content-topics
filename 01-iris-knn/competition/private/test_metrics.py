"""自包含评分器验收：直接调用真实metrics.py，核对公式及非法提交拒绝行为。"""
import csv
import io
import json
import os
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


def csv_bytes(rows, columns=("sample_id","prediction")):
    buffer=io.StringIO(newline="")
    writer=csv.writer(buffer); writer.writerow(columns); writer.writerows(rows)
    return buffer.getvalue().encode("utf-8")


def run_tests(answer_root, report):
    root=Path(answer_root).resolve()
    if (root/"metrics").is_dir(): root=root/"metrics"
    truth={}
    for name,label in [("submission_val.csv","label_val.csv"),("submission_test.csv","label_test.csv")]:
        with (root/label).open(encoding="utf-8-sig",newline="") as f:
            truth[name]=[(r["sample_id"],r["species"]) for r in csv.DictReader(f)]
    perfect={name:csv_bytes(rows) for name,rows in truth.items()}
    classes=["setosa","versicolor","virginica"]
    records=[]
    with tempfile.TemporaryDirectory(prefix="topic01-metrics-") as temp:
        temporary=Path(temp)
        def call(name, payload, expected_success, expected_scores=None, nested=False, default_submission=False, special=None):
            work=temporary/name; work.mkdir()
            sub=work/"submission.zip"
            if special=="corrupt": sub.write_bytes(b"not-a-zip")
            else:
                with zipfile.ZipFile(sub,"w",zipfile.ZIP_DEFLATED) as z:
                    for filename,content in payload.items():
                        if special=="symlink" and filename=="submission_val.csv":
                            info=zipfile.ZipInfo(filename); info.create_system=3
                            info.external_attr=(stat.S_IFLNK|0o777)<<16
                            z.writestr(info,content)
                        else: z.writestr(filename,content)
                    if special=="duplicate_member": z.writestr("submission_val.csv",perfect["submission_val.csv"])
            env=os.environ.copy(); env["ANSWER_PATH"]=str(root.parent if nested else root)
            if default_submission: env.pop("SUBMISSION_PATH",None)
            else: env["SUBMISSION_PATH"]=str(sub)
            completed=subprocess.run([sys.executable,str(root/"metrics.py")],cwd=work,env=env,text=True,capture_output=True,timeout=30)
            path=work/"score.json"
            output=json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
            success=completed.returncode==0 and output.get("status") is True
            assert success==expected_success,(name,completed.returncode,output,completed.stderr)
            if expected_success:
                assert set(output["score"])=={"public_a","private_b"}
                for key,value in expected_scores.items(): assert abs(output["score"][key]-value)<1e-12,(name,output)
            records.append({"case":name,"passed":True,"returncode":completed.returncode,"result":output})

        call("perfect",perfect,True,{"public_a":1,"private_b":1})
        call("reordered",{n:csv_bytes(list(reversed(r))) for n,r in truth.items()},True,{"public_a":1,"private_b":1})
        call("default_submission_path",perfect,True,{"public_a":1,"private_b":1},default_submission=True)
        # 另建只读内容层的等价目录，验证ANSWER_PATH/metrics。
        nested_root=temporary/"nested"; (nested_root/"metrics").mkdir(parents=True)
        import shutil
        for file in ["metrics.py","score_classification.py","label_val.csv","label_test.csv"]:
            shutil.copy2(root/file,nested_root/"metrics"/file)
        original_root=root
        root=nested_root/"metrics"
        call("nested_answer_root",perfect,True,{"public_a":1,"private_b":1},nested=True)
        root=original_root
        wrong={n:csv_bytes([(k,classes[(classes.index(v)+1)%3]) for k,v in r]) for n,r in truth.items()}
        call("all_wrong",wrong,True,{"public_a":0,"private_b":0})
        # 分别改一条，验证两个榜单的分母和相互独立性。
        for filename,score_key in [("submission_val.csv","public_a"),("submission_test.csv","private_b")]:
            rows=list(truth[filename]); key,value=rows[0]
            rows[0]=(key,classes[(classes.index(value)+1)%3])
            payload=perfect.copy(); payload[filename]=csv_bytes(rows)
            scores={"public_a":1,"private_b":1}; scores[score_key]=14/15
            call("one_wrong_"+score_key,payload,True,scores)
            mutations={
                "missing":csv_bytes(rows[:-1]),
                "duplicate_id":csv_bytes(rows+[rows[0]]),
                "unknown_id":csv_bytes([("unknown",rows[0][1])]+rows[1:]),
                "empty_id":csv_bytes([("",rows[0][1])]+rows[1:]),
                "space_id":csv_bytes([(" "+rows[0][0],rows[0][1])]+rows[1:]),
                "unknown_class":csv_bytes([(rows[0][0],"other")]+rows[1:]),
                "uppercase":csv_bytes([(rows[0][0],"SETOSA")]+rows[1:]),
                "nan":csv_bytes([(rows[0][0],"NaN")]+rows[1:]),
                "inf":csv_bytes([(rows[0][0],"Inf")]+rows[1:]),
                "empty_prediction":csv_bytes([(rows[0][0],"")]+rows[1:]),
                "wrong_prediction_column":csv_bytes(rows,("sample_id","pred")),
                "wrong_id_column":csv_bytes(rows,("id","prediction")),
                "extra_column":csv_bytes([(*r,"x") for r in rows],("sample_id","prediction","extra")),
                "empty_csv":b"sample_id,prediction\n",
            }
            for label,content in mutations.items():
                payload=perfect.copy(); payload[filename]=content
                call(label+"_"+score_key,payload,False)
        call("extra_member",{**perfect,"notes.txt":b"extra"},False)
        call("missing_member",{"submission_val.csv":perfect["submission_val.csv"]},False)
        call("nested_member",{"folder/"+n:c for n,c in perfect.items()},False)
        call("duplicate_member",perfect,False,special="duplicate_member")
        call("symlink",perfect,False,special="symlink")
        call("corrupt",{},False,special="corrupt")
        call("too_large",{**perfect,"submission_val.csv":b"x"*(1024*1024+1)},False)
    result={"passed":True,"case_count":len(records),"verification_level":"local_subprocess","cases":records}
    Path(report).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"passed":True,"case_count":len(records)},ensure_ascii=False))
    return result


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--answer-path",default=os.environ.get("ANSWER_PATH",str(Path(__file__).parent)))
    p.add_argument("--report",default="metrics_test_report.json")
    a=p.parse_args(); run_tests(a.answer_path,a.report)
