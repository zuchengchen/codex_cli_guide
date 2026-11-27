# Codex CLI 中文课程

从安装和登录开始，在一个小型待办清单仓库里体验读代码、补测试、修复问题和审查改动，再把同一个检查接入脚本。适合会一点命令行、第一次系统使用 Codex CLI 的读者。

两版于 2026 年 11 月 27 日按 **Codex CLI 0.172.0** 稳定版核对。 [官方发布记录](https://github.com/openai/codex/releases/tag/rust-v0.172.0)

| 读法 | PDF | LaTeX 源文件 |
| --- | --- | --- |
| 课堂跟做和复习 | [讲义摘要](tutorials/codex_cli_handout.pdf) | [讲义源码](tutorials/codex_cli_handout.tex) |
| 自学和查阅完整步骤 | [长版教程](tutorials/codex_cli_tutorial.pdf) | [教程源码](tutorials/codex_cli_tutorial.tex) |

两份资料共用 [待办清单练习](tutorials/examples/todo-demo/)，用到 Git 和 Python 3 标准库。可按 PDF 的步骤从仓库根目录把示例复制到新目录再操作。 [仓库规则示例](tutorials/examples/AGENTS.md.example) · [GitHub Actions 示例](tutorials/examples/github-actions-codex-check.yml)

## 从源码构建

在仓库根目录运行以下命令。需要支持中文的 XeLaTeX 环境和 `latexmk`，PDF 会生成到临时目录。

```bash
build_dir=$(mktemp -d)
latexmk -norc -cd -xelatex -halt-on-error -outdir="$build_dir" \
  tutorials/codex_cli_handout.tex tutorials/codex_cli_tutorial.tex
```

初稿由 Codex CLI 配合 GPT-5.4 整理。 [教程写作提示词](prompts/codex_cli_tutorial_prompt.txt)
