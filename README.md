# 日语学习 Skills

[标日语法查询](skills/biaori-grammar-inline/SKILL.md) 收录第二版《新版中日交流标准日本语》初级、中级上下四册的 1,042 个条目。安装一个 `SKILL.md` 即可按日文例句或条目 ID 查到课次和原书页码。

## Codex

下载或克隆本仓库后，在仓库根目录运行（macOS / Linux）：

```sh
mkdir -p ~/.agents/skills/biaori-grammar-inline
cp skills/biaori-grammar-inline/SKILL.md ~/.agents/skills/biaori-grammar-inline/
```

在对话中输入 `$biaori-grammar-inline` 并附上问题。如果刚安装的技能未出现在列表中，重启 Codex。

## Gemini

在 Gemini 网页版打开 **自定义 → Skills → 创建 → 上传**，选择下载到本地的 [SKILL.md](skills/biaori-grammar-inline/SKILL.md) 并保存。新开对话，选中 `biaori-grammar-inline` 后提问。如果已安装同名技能，用新文件替换即可。

## 普通大模型聊天

在支持 Markdown 附件的聊天中上传同一个 `SKILL.md`，然后提问：

> 请按附件里的索引查「天気予報によると、明日は雨が降るそうです」中的「そうです」，给出用法、课次、原书页码和条目 ID。

核对结果：传闻，初级下册第 32 课，原书第 82 页，`E2-P098-B02`。

## 完整参考资料

需要核对教材讲解和例句时，可查阅[四册合并 TXT](data/biaori-index.txt)。该文件单独保存，安装技能时只需上面的 Markdown 文件。
