# 日语学习 Skills

每个技能都是一个可独立使用的 `SKILL.md`，可按日文例句或条目 ID 查询课次和原书页码。

## 标日语法查询

第二版《新版中日交流标准日本语》的初级、中级可按册查询，也可用初中级四册总索引跨册查询。高级上下册共用一个技能，支持按日文例句、句型或以 `A1-`（上册）、`A2-`（下册）开头的条目 ID 查询。

| 范围 | 课次 | 条目数 | 技能 |
| --- | --- | ---: | --- |
| 初级上册 | 第 1–24 课 | 221 | [`$biaori-grammar-e1`](skills/biaori-grammar-e1/SKILL.md) |
| 初级下册 | 第 25–48 课 | 201 | [`$biaori-grammar-e2`](skills/biaori-grammar-e2/SKILL.md) |
| 中级上册 | 第 1–16 课 | 301 | [`$biaori-grammar-i1`](skills/biaori-grammar-i1/SKILL.md) |
| 中级下册 | 第 17–32 课 | 319 | [`$biaori-grammar-i2`](skills/biaori-grammar-i2/SKILL.md) |
| 初中级四册总索引 | 初级、中级上下册 | 1,042 | [`$biaori-grammar`](skills/biaori-grammar/SKILL.md) |
| 高级上下册 | 上册第 1–12 课，下册第 13–24 课 | 534 | [`$biaori-grammar-advanced`](skills/biaori-grammar-advanced/SKILL.md) |

高级技能收录 317 条课文与会话讲解、217 条书后索引记录。同一句型可能同时出现在讲解和书后索引中。

校订初中级条目时，请同步更新四册总索引和对应分册。高级条目统一在高级技能中维护。

## 大家的日语语法查询

《大家的日语》分册技能可单独使用，涵盖语法、会话表达和补充用法。跨册查询或不确定册次时，使用四册总索引。

| 范围 | 课次 | 条目数 | 技能 |
| --- | --- | ---: | --- |
| 初级 1（第二版） | 第 1–25 课 | 375 | [`$minna-grammar-e1`](skills/minna-grammar-e1/SKILL.md) |
| 初级 2（第二版） | 第 26–50 课 | 325 | [`$minna-grammar-e2`](skills/minna-grammar-e2/SKILL.md) |
| 中级 1 | 第 1–12 课 | 241 | [`$minna-grammar-i1`](skills/minna-grammar-i1/SKILL.md) |
| 中级 2 | 第 13–24 课 | 344 | [`$minna-grammar-i2`](skills/minna-grammar-i2/SKILL.md) |
| 四册总索引 | 初级 1、2 和中级 1、2 | 1,285 | [`$minna-grammar`](skills/minna-grammar/SKILL.md) |

校订《大家的日语》条目时，请同步更新总索引和对应分册。

## TRY! N1 语法查询

[`$try-n1-grammar`](skills/try-n1-grammar/SKILL.md) 内置《TRY 新日语能力考试 N1 语法必备》十章的 123 条语法、书后句型变体和 Plus 补充句型。可按原书编号、日语例句或句型查询章节和印刷页码。上传这一个 `SKILL.md` 即可在 Gemini 导入。

## Codex

下载或克隆本仓库后，在仓库根目录运行以下命令安装语法查询技能（macOS / Linux）。也可以只在 `in` 后列出所需的技能名。

```sh
for skill in \
  biaori-grammar biaori-grammar-e1 biaori-grammar-e2 biaori-grammar-i1 biaori-grammar-i2 \
  biaori-grammar-advanced \
  minna-grammar minna-grammar-e1 minna-grammar-e2 minna-grammar-i1 minna-grammar-i2 \
  try-n1-grammar
do
  mkdir -p "$HOME/.agents/skills/$skill"
  cp "skills/$skill/SKILL.md" "$HOME/.agents/skills/$skill/"
done
```

在对话中输入技能名并附上问题，例如 `$biaori-grammar-e2`。如果刚安装的技能未出现在列表中，重启 Codex。

## Gemini

在 Gemini 网页版打开 **自定义 → Skills → 创建 → 上传**，选择所需教材或分册的 `SKILL.md` 并保存。新开对话，选中对应技能后提问。如果已安装同名技能，用新文件替换即可。

## 普通大模型聊天

在支持 Markdown 附件的聊天中上传所需教材或分册的 `SKILL.md`。使用标日初级下册或总索引时，可以这样提问。

> 请按附件里的索引查「天気予報によると、明日は雨が降るそうです」中的「そうです」，给出用法、课次、原书页码和条目 ID。

核对结果：传闻，初级下册第 32 课，原书第 82 页，`E2-P098-B02`。

使用标日高级技能时，可以同时查课文讲解页和书后索引页。

> 请查高级上册「～に限らず」的讲解页和书后索引页，并给出各自的条目 ID。

高级上册第 1 课在原书第 11 页讲解「～に限らず」（`A1-L01-G05`），书后索引在第 268 页列出该句型（`A1-L01-I05`）。

使用《大家的日语》初级 2 或总索引时，可以这样提问。

> 请按附件里的索引对比「降りそうです」和「降るそうです」，给出用法、课次、原书页码和条目 ID。

「降りそうです」表示即将下雨的迹象，见初级 2 第 43 课，原书第 218 页，`MN-E2-L43-G01-U01`。「降るそうです」表示传闻，见同册第 47 课，原书第 268 页，`MN-E2-L47-G01`。
