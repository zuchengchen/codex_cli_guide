# Codex CLI 中文课程

第一次用终端也可以跟做。前 3 节带你安装和登录 Codex CLI、发出第一条消息，再打开它创建的文本文件。跟做只需要 Codex CLI 和一个能使用 Codex 的 ChatGPT 账户。

两版于 2026 年 11 月 27 日按 **Codex CLI 0.172.0** 稳定版核对。 [官方发布记录](https://github.com/openai/codex/releases/tag/rust-v0.172.0)

| 读法 | PDF | LaTeX 源文件 |
| --- | --- | --- |
| 第一次上手或课堂跟做 | [零基础讲义](tutorials/codex_cli_handout.pdf) | [讲义源码](tutorials/codex_cli_handout.tex) |
| 自学和查阅完整步骤 | [长版教程](tutorials/codex_cli_tutorial.pdf) | [教程源码](tutorials/codex_cli_tutorial.tex) |

想试试改代码，可以接着做选做练习。长版会带你准备 Git 和 Python 3，把两个练习文件复制到新文件夹，先看测试怎么失败，修好后再自己确认。 [待办清单练习文件](tutorials/examples/todo-demo/)

长版也可以按目录查阅会话恢复、项目规则、Goal 和自动检查。 [仓库规则示例](tutorials/examples/AGENTS.md.example) · [GitHub Actions 示例](tutorials/examples/github-actions-codex-check.yml)

## 从源码构建

在仓库根目录运行以下命令。需要支持中文的 XeLaTeX 环境和 `latexmk`，PDF 会生成到临时目录。

```bash
build_dir=$(mktemp -d)
latexmk -norc -cd -xelatex -halt-on-error -outdir="$build_dir" \
  tutorials/codex_cli_handout.tex tutorials/codex_cli_tutorial.tex
```

初稿由 Codex CLI 配合 GPT-5.4 整理。 [教程写作提示词](prompts/codex_cli_tutorial_prompt.txt)
