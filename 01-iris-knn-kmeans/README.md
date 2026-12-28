# 专题01：鸢尾花分类与聚类：KNN 和 KMeans 入门

本目录保留一份源码；平台要求的重复目录在打包时生成，不提交生成ZIP。

| 唯一来源 | 用途 |
|---|---|
| lesson/专题01_KNN与KMeans.ipynb | 完整学习Notebook，从lesson目录运行 |
| lesson/baseline.ipynb | 学生基线，从lesson运行，输出到outputs/baseline |
| lesson/打开即读.html | 阅读版，需保留public目录以加载两项互动 |
| lesson/data | 公开学习数据；train.csv与validation.csv也用于构建平台训练包 |
| lesson/public | 唯一的互动HTML和图片目录；构建时复制到平台train/public |
| competition/package/baseline.ipynb | 平台路径适配版基线，与本地学习基线用途不同，并非重复副本 |
| competition/package/problem.md、problem_en.md | 中英文题面 |
| competition/package/requirements.txt | 唯一依赖清单 |
| competition/package/test | 平台A/B输入及格式示例，挂载为DATA_PATH |
| competition/package/metrics | 唯一评分源码与A/B标签，挂载为ANSWER_PATH |
| competition/package/train/data_dictionary.* | 平台数据字典 |
| competition/private/refresult.ipynb | 平台作者版参考，读取TRAIN_PATH/DATA_PATH |
| competition/private/test_metrics.py | 唯一评分器测试程序 |
| teacher/reference.ipynb | 本地完整教学参考，从lesson运行；与平台参考的路径和交叉验证功能不同 |
| teacher/check_process.py、test_labels.csv | 独立过程核对程序及本地30条总预测核对标签 |
| verification | 实测摘要和逐折分数；student_score.json亦为相同成绩的本地参考结果 |
| environment.json、competition/contract.json | 镜像配置与输出约定 |

## 生成可上传的完整平台ZIP

```shell
python build_competition.py
```

生成`dist/competition-upload-v002.zip`，内部包含完整的baseline、train、test、metrics、题面和依赖。脚本把lesson中的唯一数据和互动复制到临时目录再打包，源目录中不保留第二份。dist是生成物，已被Git忽略。不要直接把去重后的competition/package模板当作完整平台包。

公开学习数据与测试输入只保留各自用途所需文件；A/B拆分文件和30条本地总表虽然相关，但格式及运行入口不同，不是可直接互换的重复文件。

## 接入步骤

1. 使用lesson查看学习体验。数据和互动保持相对路径；Notebook内嵌HTML的平台兼容性仍需页面验证。
2. 运行构建脚本。将生成ZIP、competition/private及contract.json交给官方建赛流程，按角色配置train、test与metrics。生成ZIP是教师作者输入，不是给学生的附件。
3. 按environment.json配置镜像；TRAIN_PATH是作者本地复核约定，导入时应适配真实训练挂载路径，并非平台自动注入保证。
4. 重新进行v002远端验收。本仓库操作不等于导入奇点课堂，也不发布竞赛。

评分器测试示例（在本目录运行）：

```shell
python competition/private/test_metrics.py --answer-path competition/package/metrics --report dist/metrics-test-report.json
```

## 提交契约与验证边界

平台执行学生Notebook并收集submission.zip；内部只允许submission_val.csv、submission_test.csv，表头sample_id,prediction，对应测试A/B各15条。test/val.csv不是公开验证集。

基线未削弱：标准化＋K=5，测试28/30；参考是训练标签指导的一维LDA组合＋K=5，测试30/30。500轮平均94.58%→96.34%，369胜75平56负。严格稳定性门槛未全过，不标记全项通过；旧测试也不是新盲测。

v001镜像验收与当前v002本地实测分别记录；v002未远端验收、未上架。

## 公开范围

本仓库按所有者要求公开，包含教师参考、评分脚本和答案标签；历史提交亦可能含完整作者包。它适合内容共享与复现，不再作为隐藏答案的保密存储。实际组织课程评测时，学生分发仅取lesson，评分答案按平台隐藏角色配置。

## v003 待人审读样板

主Notebook现按“先看结果→互动预测→手写3个KNN函数→自测→与调库版对照→排错→KMeans手算→导出”展开；空白实现不生成本轮最终提交。

`lesson/拓展实验_组合特征与改进.ipynb`为可选改进拓展，保留v002的LDA与重复对照；`teacher/brain_gym_reference.ipynb`为当前完整课堂示范（含练习答案），原reference.ipynb保留为独立算法对照。手写基线和组合改进仍分别核对，不用“测试通过”替代真人阅读体验验收。

v003是按用户反馈制作的共创审读稿，尚未经过真人试学，也未进行v003目标镜像验收。教材标题与学习入口已更新，旧赛事题目与平台未改、未上架。
