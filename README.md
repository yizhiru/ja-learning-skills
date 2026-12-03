# 日语学习 Skills

- [标日语法查询](skills/biaori-grammar/SKILL.md) 收录第二版《新版中日交流标准日本语》初级、中级上下四册的 1,042 个条目。
- [大家的日语语法查询](skills/minna-grammar/SKILL.md) 收录《大家的日语》初级 1、2（第二版）和中级 1、2 的 1,285 个条目，包含语法、会话表达和补充用法。

每套教材用一个 `SKILL.md`，可按日文例句或条目 ID 查询课次和原书页码。

## Codex

下载或克隆本仓库后，在仓库根目录运行以下命令安装两个技能（macOS / Linux）。

```sh
mkdir -p ~/.agents/skills/biaori-grammar
cp skills/biaori-grammar/SKILL.md ~/.agents/skills/biaori-grammar/
mkdir -p ~/.agents/skills/minna-grammar
cp skills/minna-grammar/SKILL.md ~/.agents/skills/minna-grammar/
```

在对话中输入 `$biaori-grammar` 或 `$minna-grammar` 并附上问题。如果刚安装的技能未出现在列表中，重启 Codex。

## Gemini

在 Gemini 网页版打开 **自定义 → Skills → 创建 → 上传**，选择上方对应教材的 `SKILL.md` 并保存。新开对话，选中 `biaori-grammar` 或 `minna-grammar` 后提问。如果已安装同名技能，用新文件替换即可。

## 普通大模型聊天

在支持 Markdown 附件的聊天中上传对应教材的 `SKILL.md`。使用标日技能时，可以这样提问。

> 请按附件里的索引查「天気予報によると、明日は雨が降るそうです」中的「そうです」，给出用法、课次、原书页码和条目 ID。

核对结果：传闻，初级下册第 32 课，原书第 82 页，`E2-P098-B02`。

使用大家的日语技能时，可以这样提问。

> 请按附件里的索引对比「降りそうです」和「降るそうです」，给出用法、课次、原书页码和条目 ID。

「降りそうです」表示即将下雨的迹象，见初级 2 第 43 课，原书第 218 页，`MN-E2-L43-G01-U01`。「降るそうです」表示传闻，见同册第 47 课，原书第 268 页，`MN-E2-L47-G01`。
