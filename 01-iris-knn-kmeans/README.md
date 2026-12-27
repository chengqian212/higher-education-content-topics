# 专题01：鸢尾花分类与聚类：KNN 和 KMeans 入门

## 资源与使用方式

| 路径 | 用途与可见性 |
|---|---|
| lesson/专题01_KNN与KMeans.ipynb | 完整学习Notebook；代码工作目录为lesson，使用data和public相对路径 |
| lesson/baseline.ipynb | 学生本地可运行基线，输出到outputs/baseline |
| lesson/打开即读.html | 阅读版讲义；3张图片已嵌入；2个互动通过public下的HTML加载，需保留目录结构 |
| lesson/data、lesson/public | 公开数据、互动与参考图，随课件一起导入 |
| competition/package/baseline.ipynb | 平台作者版Baseline，须在平台导入阶段适配训练挂载路径 |
| competition/package/train | 公开训练与验证信息；供Baseline参考 |
| competition/package/test | 隐藏测试输入：挂载为DATA_PATH；val.csv/test.csv对应A/B测试部分，不是公开验证集 |
| competition/package/metrics | 隐藏评分程序和标签：挂载为ANSWER_PATH；勿给学生 |
| competition/private/refresult.ipynb | 平台教师参考；仅教师可见，TRAIN_PATH/DATA_PATH为作者本地复核入口 |
| competition/private/test_metrics.py | 评分器正反例测试；仅教师可见 |
| teacher/reference.ipynb | 完整本地参考，工作目录为lesson，输出到outputs/reference |
| teacher/check_process.py | KMeans过程练习的独立核对程序；不混入分类榜单 |
| environment.json | 目标镜像、依赖实测版本与路径适配约定 |
| verification | 可复核实测摘要和逐折分数，不含会话及原始排障日志 |
| competition-upload-v002.zip | 平台作者输入ZIP：内部即baseline、train、test、metrics、题面与依赖；包含隐藏标签，仅供教师导入 |

## 建议接入顺序

1. 先用lesson目录查看完整学习体验，保持data/public与Notebook的相对路径；Notebook内嵌HTML是否受平台限制仍需实际页面验证。
2. 用competition-upload-v002.zip及competition/private、contract.json交给官方建赛流程；公开train，隐藏test和metrics。不要把整套教师资源作为学生附件。
3. 配置environment.json指定的镜像和实际数据挂载路径。TRAIN_PATH是作者环境约定，并非承诺平台自动注入；Baseline与参考都须按官方导入流程适配。
4. 在目标镜像上重新执行v002参考与评分器，确认产物收集和分数。该仓库只备料，不代表已经导入或上架。

## 提交与评测

学生赛事入口提交Notebook，由平台执行产生submission.zip。ZIP内部只允许submission_val.csv与submission_test.csv，两者表头均为sample_id,prediction；分别对应测试A/B各15条。lesson本地还保留30条总预测、配置、交叉验证对照和KMeans过程记录。

分类基线固定标准化＋K=5，数据和基线没有削弱。参考为训练标签指导的一维LDA组合＋K=5。本地真实内核：基线28/30，主Notebook与参考30/30，平台目录参考本地A/B均1.0。

500轮内部重复对照平均94.58%→96.34%，369胜75平56负。自设严格稳定性门槛未完全通过，不能标为全项验收通过。数据重复使用且旧测试已用于历史验收，不是全新盲测；详见verification。

## 当前平台状态边界

原v001镜像验收通过、竞赛已创建且未上架；本目录是本地v002备料，未上传奇点课堂、未远端验证。不要把v001远端通过当作v002通过，也不要自动发布。
