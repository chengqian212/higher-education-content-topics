# 开头与KNN样板 v003：审读入口

打开即读.html与专题01_KNN.ipynb为本次KNN独立样板，课内预计46分钟，后续竞赛30～40分钟，合计76～86分钟。算法部分不设独立B练习，实际应用中安排标准化和距离加权投票两个B任务。

HTML可以阅读、操作KNN互动和查看实际运行输出，不能执行Python。Notebook按顺序运行，四项测量数据放在data；HTML与Notebook的参考图片和KNN互动均通过GitHub Raw加载，需要联网；public保留素材源文件。

普通版、调库版完整提供。标准化任务需完成fit_standardizer、transform_features并修正prepare_standardized，距离加权任务需完成student_vote；两者有独立测试与可展开的参考实现。未填写时明确显示未通过；正式基线独立使用StandardScaler，不代表标准化实操完成。后续竞赛可直接复用课内交叉验证代码，自行扩展多K比较、方案选择与预测提交，无需从头重写。

旧课件快照保存在05_验收记录/开头与KNN样板_v003/改写前。原独立baseline.ipynb、拓展实验、旧分发ZIP保留。当前课件同步到GitHub资料目录，未上传或发布奇点课堂。
