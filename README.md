# 日语学习 Skills

这个仓库收集可重复使用的日语学习技能。每个技能在 `skills/` 下有独立目录，打开对应的 `SKILL.md` 即可查看适用场景和使用方法。

## 已收录的技能

| 技能 | 适用场景 |
| --- | --- |
| [标日语法查询](skills/biaori-grammar/SKILL.md) | 阅读日文时，根据句中表达的接续和含义，在第二版《新版中日交流标准日本语》初级、中级共四册中定位语法讲解，查到对应的课次和页码。 |

## 在 Codex 中使用

先将仓库克隆或下载到本地。在仓库根目录运行以下命令，将完整技能安装到当前用户的 Codex 技能目录（macOS / Linux）。

```sh
mkdir -p ~/.agents/skills
cp -R skills/biaori-grammar ~/.agents/skills/
```

在 Codex 对话中输入下面的问题。如果技能没有出现，重启 Codex 后再试。[Codex 技能文档](https://developers.openai.com/codex/skills)

> $biaori-grammar 请查「天気予報によると、明日は雨が降るそうです」里的「そうです」表示什么，并给出教材出处。

## 在普通大模型聊天中使用

1. 打开支持附件检索的聊天，将 [references 目录](skills/biaori-grammar/references/)里的 `初级上.txt`、`初级下.txt`、`中级上.txt`、`中级下.txt` 一起上传。
2. 把 [SKILL.md](skills/biaori-grammar/SKILL.md) 的正文粘贴为聊天指令，再发送上面的日语问题，省略开头的 `$biaori-grammar`。

**核对示例**：「降るそうです」表示传闻，对应初级下册第 32 课，原书第 82 页、PDF 第 98 页，条目 ID 为 `E2-P098-B02`。

## 添加技能

1. 在 `skills/` 下创建一个以技能命名的目录，例如 `skills/listening-practice/`。
2. 在目录中编写 `SKILL.md`，说明学习目标、使用步骤，并给出一个可以直接尝试的例子。配套资料可以放在同目录的 `references/` 中。
3. 在上表添加技能链接和适用场景，方便按学习需求查找。
