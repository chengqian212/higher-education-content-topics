# Python手搓KNN算法：用机器学习实现鸢尾花分类

当前课件只讲KNN，课内约46分钟，后续课程竞赛约30～40分钟，总计76～86分钟。目录名为01-iris-knn，GitHub素材链接与该目录同步。

| 路径 | 内容 |
|---|---|
| lesson/专题01_KNN.ipynb | 学生主课件：直接阅读、操作已显示的互动、运行代码并完成两个实际应用练习 |
| lesson/打开即读.html | 主Notebook的配套阅读预览，保留示例输出，不作为学生实操入口 |
| lesson/阅读讲义.md | 与主Notebook同步的文字讲义 |
| lesson/data、lesson/public | 数据与GitHub素材的唯一来源；旧聚类素材未用于当前主课件 |
| lesson/baseline.ipynb | 独立本地分类基线；从lesson目录运行 |
| teacher/brain_gym_reference.ipynb | 当前课堂完成示例；包含两个练习的参考代码，工作目录为lesson |
| lesson/拓展实验_组合特征与改进.ipynb | 唯一保留的LDA组合特征扩展；重复的teacher/reference.ipynb已移除 |
| teacher/check_process.py | 保留的旧聚类过程核对工具，不属于当前KNN课件 |
| competition | KNN鸢尾花分类挑战：题面、v002分类基线、评分程序和平台参考 |
| verification/brain_gym_v003.json | 当前课件本地运行与练习检查摘要 |
| verification中的v002与稳定性文件 | 历史改进实验记录，不表示当前课件或赛事已完成远端验收 |

## 学习与竞赛

后续竞赛名称：**KNN鸢尾花分类挑战**（KNN Iris Classification Challenge）。

课内B1要求学生编写标准化函数并修正验证数据的处理调用；B2要求实现距离加权投票，运行填写函数的同一个单元即可查看10项检查结果。参考实现用于对照，不要求直接复制答案。

学生直接在主Notebook中按顺序学习、运行和修改代码；互动使用原始HTML（raw）单元直接显示GitHub Pages网页，无需运行Python，算法代码运行后的结果显示在对应代码格下方。HTML仅供预览相同内容，不需要在学习过程中另行切换。

后续竞赛可复用课内交叉验证代码，自行完成多K比较、方案选择与预测提交，无需从头重写。正式基线维持标准化、K=5和等票投票，未为演示改进而削弱。

## 素材链接

参考图片使用本仓库lesson/public下的GitHub Raw链接；互动使用GitHub Pages地址https://chengqian212.github.io/higher-education-content-topics/01-iris-knn/lesson/public/knn.html，在奇点课堂中使用format=text/html、raw_mimetype=text/html的raw单元直接展示；已实测正文Markdown会过滤iframe、预保存text/html输出仅显示普通文本，因此不采用这两种导入形式。HTML预览使用同一个网页链接直接显示，无需运行Python加载代码。需要联网，GitHub自身的Notebook静态预览不代表奇点课堂显示效果。

## 生成平台资料包

在本目录运行 `python build_competition.py`，生成 `dist/competition-upload-v002.zip`。构建时从lesson复制数据和素材，dist不提交GitHub。评分器检查命令：

```shell
python competition/private/test_metrics.py --answer-path competition/package/metrics --report dist/metrics-test-report.json
```

提交ZIP只包含submission_val.csv与submission_test.csv，均为sample_id,prediction两列，对应A/B各15条。平台模板、评分契约和历史参考配置保持v002；当前课件不是新增的赛事远端验收结果。v002历史LDA参考成绩与当前课堂加权练习的成绩须分别阅读，不能混用。

当前课件已按用户授权导入奇点课堂当前草稿小节，验证了互动直接显示与按钮操作；未发布课程或竞赛，尚未进行平台算法内核运行验收。仓库按所有者要求公开，教师参考和评分标签也公开；学生使用lesson，实际评测的答案需在平台按角色配置。
