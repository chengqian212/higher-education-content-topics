# Python手搓KNN算法：用机器学习实现鸢尾花分类

当前课件只讲KNN，课内约46分钟，后续课程竞赛约30～40分钟，总计76～86分钟。目录名保留原有名称，以保持GitHub素材链接有效。

| 路径 | 内容 |
|---|---|
| lesson/专题01_KNN.ipynb | 当前学生Notebook：原理、普通手写版、Scikit-learn版、两个实际应用练习 |
| lesson/打开即读.html | 阅读入口；代码在Notebook中运行，图片和互动通过GitHub Raw加载 |
| lesson/阅读讲义.md | 与主Notebook同步的文字讲义 |
| lesson/data、lesson/public | 数据与GitHub素材的唯一来源；旧聚类素材未用于当前主课件 |
| lesson/baseline.ipynb | 独立本地分类基线；从lesson目录运行 |
| teacher/brain_gym_reference.ipynb | 当前课堂完成示例；包含两个练习的参考代码，工作目录为lesson |
| lesson/拓展实验_组合特征与改进.ipynb | 唯一保留的LDA组合特征扩展；重复的teacher/reference.ipynb已移除 |
| teacher/check_process.py | 保留的旧聚类过程核对工具，不属于当前KNN课件 |
| competition | 既有v002分类竞赛模板、评分程序和平台参考 |
| verification/brain_gym_v003.json | 当前课件本地运行与练习检查摘要 |
| verification中的v002与稳定性文件 | 历史改进实验记录，不表示当前课件或赛事已完成远端验收 |

## 学习与竞赛

课内B1要求学生编写标准化函数并修正验证数据的处理调用；B2要求实现距离加权投票，运行填写函数的同一个单元即可查看10项检查结果。参考实现用于对照，不要求直接复制答案。

主Notebook与HTML的讲解和练习内容相同。HTML保留示例运行输出，Notebook初始不带输出，需按顺序运行后查看自己的结果与互动；两者的显示差异不表示课程版本不同。

后续竞赛可复用课内交叉验证代码，自行完成多K比较、方案选择与预测提交，无需从头重写。正式基线维持标准化、K=5和等票投票，未为演示改进而削弱。

## 素材链接

HTML与Notebook均使用本仓库lesson/public下的GitHub Raw图片和互动HTML。GitHub普通文件预览不执行交互脚本；Notebook读取HTML后内嵌，阅读页同样读取Raw内容显示互动，需要联网。

## 生成平台资料包

在本目录运行 `python build_competition.py`，生成 `dist/competition-upload-v002.zip`。构建时从lesson复制数据和素材，dist不提交GitHub。评分器检查命令：

```shell
python competition/private/test_metrics.py --answer-path competition/package/metrics --report dist/metrics-test-report.json
```

提交ZIP只包含submission_val.csv与submission_test.csv，均为sample_id,prediction两列，对应A/B各15条。平台模板、评分契约和历史参考配置保持v002；当前课件不是新增的赛事远端验收结果。v002历史LDA参考成绩与当前课堂加权练习的成绩须分别阅读，不能混用。

本次只同步GitHub资料，未上传、更新或发布奇点课堂。仓库按所有者要求公开，教师参考和评分标签也公开；学生使用lesson，实际评测的答案需在平台按角色配置。
