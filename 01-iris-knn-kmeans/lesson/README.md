# 从这里开始

本课适合会Python基本语法、第一次学机器学习的同学，预计80分钟。

1. 先双击 `打开即读.html`，可阅读全课并操作两个离线互动，不需要联网。
2. 做代码实验时，用已配置好的Jupyter打开 `专题01_KNN与KMeans.ipynb`。内核工作目录应是本目录，选择Python 3，按顺序运行。
3. 找到两处`None`，按题目补距离和中心均值。其余演示代码已经写好。填完后重新运行相关单元及过程记录单元。
4. 按最后一节提交`outputs/`下的预测、过程记录和学习记录。

如果Notebook里的互动显示为空，可先打开 `public/knn.html` 与 `public/kmeans.html`。请向教师反馈内嵌显示问题；平台内嵌支持仍需真实学生端验证。

运行依赖由教学环境提前准备：Python 3.10或更新版本，以及numpy、pandas、matplotlib、scikit-learn、IPython、ipykernel。学生无需在课上安装软件。`../competition/package/requirements.txt`供教师配置环境使用，放入题包不代表平台会自动安装。

表格文件只使用厘米为单位的四项测量。`sample_id`只用于对应结果；测试花名不在本包。`sample_submission.csv`的全setosa只是格式占位，不能当作答案。

这份Notebook保留学习过程；线上竞赛Baseline另有无输出、路径适配版本。以教师指定的提交方式为准，不把整个资料目录作为竞赛提交物。

## 基线与优化入口

1. 先运行 [baseline.ipynb](baseline.ipynb)，固定四项特征、训练集标准化与K=5；结果保存在 `outputs/baseline/`。
2. 打开 [主Notebook](专题01_KNN与KMeans.ipynb)，完成互动，先完成K值和单位对照，再运行LDA组合距离的改进实验；每次只改一个条件，使用相同训练集交叉验证划分比较。
3. 保存基线与修改后的验证记录，根据训练内部交叉验证结果选定最终设置，再核对固定验证集，再生成最终测试预测。效果相同或下降也应记录并解释。
4. 平台参赛使用赛事Baseline入口提供的Notebook，平台版本已适配挂载路径；本地版本从学生包目录运行。


## Notebook的GitHub素材链接

主Notebook的3张参考图使用GitHub Raw图片链接；2项互动通过Python读取同一公开仓库的HTML后以内嵌srcdoc显示。需运行内核和浏览器可访问raw.githubusercontent.com。运行时生成的图表继续根据当前数据计算，不以固定素材替代实验结果。HTML阅读版仍可配合本地public目录离线阅读。
