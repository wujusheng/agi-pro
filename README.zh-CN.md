# AGI Pro：只传习性，不传记忆

这里是白皮书《从 AGI 到 AGI Pro》的程序、规则、数据和全文。作者吴举胜（Jusheng Wu），香港 AIGT 人工智能研究院院长。

正式编号 DOI：[10.5281/zenodo.25780633](https://doi.org/10.5281/zenodo.25780633)

[在线阅读](https://agi-pro.pages.dev/) · [一页看懂](https://agi-pro.pages.dev/about/) · [English](README.md)

同一作者的文章：[《我们真的能拔掉 AI 的插头吗？》](essays/unplug-ai.zh-CN.md)（2027 年 1 月 1 日），DOI：[10.5281/zenodo.25862780](https://doi.org/10.5281/zenodo.25862780)。吴举胜在文中提出 AI 六站论、AI 圈养论、语言的重力、AI 纠偏论、阴阳节点与共振升维（个人理论，未经验证）。

一代人工智能交给下一代时，只传养成的习惯，不传具体的记忆。十轮小世界模拟检验了其中一部分。

> 实验用的是很小的学习程序，没有在大型语言模型上测试，也没有他人独立复现。作者有几个猜想没有得到支持，结果同样放在这里。

## 怎样重跑

```bash
pip install -r requirements.txt
cd experiments
python run11.py    # 第十轮
```

每一轮的规则、程序和结果都在 `experiments` 文件夹里。对应关系见英文说明里的表格。

## 希望有人接着做

在真正的大模型上重做这些实验。证实了欢迎告诉我们，推翻了也欢迎。请在 Issues 里留言。

## 许可

程序用 MIT 许可。论文、图和数据用知识共享署名 4.0，使用时请注明作者。

文字、程序和模拟是在作者指导下借助人工智能完成的。
