# 让邻居帮忙认花：鸢尾花分类课堂练习

你得到一些已经知道花名的鸢尾花记录。每条记录含萼片长、萼片宽、花瓣长、花瓣宽，单位为厘米。请用这些测量预测新花的类别，并能说明一条预测的近邻依据。本题配合约80分钟的KNN/KMeans入门专题，面向会Python但没学过机器学习的学生。

## 数据和使用边界

公开数据为90条训练记录`train.csv`与30条带标签的验证记录`validation.csv`。Baseline只用90条训练记录拟合标准化和KNN，用验证集比较方案；ID不作特征，不使用其他外部数据或从外部查到的测试花名。Iris为公开数据，本题明确用于课堂练习，不声称测试答案不可公开查询。

原测试30条再分成A/B各15条，每类各5条，形成`test/val.csv`与`test/test.csv`。这里的A榜val文件不是公开验证集。分组来自原教材固定划分，不重新把150条洗牌。

模型只使用四列：`sepal_length_cm`、`sepal_width_cm`、`petal_length_cm`、`petal_width_cm`。类别仅限`setosa`、`versicolor`、`virginica`。`sample_id`为唯一对应编号。

## 提交

平台运行模式上传Notebook，运行完成后在当前目录生成`submission.zip`。ZIP根目录必须且只能包含`submission_val.csv`与`submission_test.csv`，分别对应A/B输入。每个CSV的列必须依次为`sample_id,prediction`，覆盖对应输入的全部ID，无索引列。占位样例不是真实答案。

## 评分

按ID对齐，分别计算A/B的Accuracy：正确条数除以应交15条，范围0到1，越高越好。行序不影响分数；缺行、多行、重复或未知ID、非法类别、空值、错误列名以及非法ZIP均拒绝。每榜只有15条，单条误差约6.67个百分点，不能把细微名次差当作模型能力的普遍结论。总次数、每日次数、赛程和榜单显示以实际建赛回读配置为准。

KMeans不进入本排行榜。21点分配/中心更新/簇内平方距离在专题Notebook和教师过程脚本中单独自动核对；不拿簇编号与花名直接比较准确率。文字解释是学习记录，不设主观论证分。

## 资源与来源

离线HTML在公开`train/public/`中；完整任务式讲义、主Notebook和教师过程说明另见专题学习包。平台内嵌脚本效果尚待学生端实测，独立HTML仅作备用入口。依赖必须预先配置，运行中不安装或下载。

直接复用本地《机器学习与可信实验》1.3、2.3原实验；数据源头为[Fisher, R. (1936). Iris. UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris)，DOI:10.24432/C56C76，UCI页面标注CC BY 4.0。保留教材编号和数据版本。

<!-- dataset-statistics:start -->
样本数：训练 120；A 榜 15；B 榜 15；评测合计 30；总计 150。标签表和辅助表不重复计入样本。
<!-- dataset-statistics:end -->
