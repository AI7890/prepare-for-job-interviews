# Prepare for Job Interviews · 求职面试准备

一款以简历原文为依据的中文求职 Skill，面向实习、校招、社招与转岗。

把简历和职位描述交给支持 Skill 的 AI 助手，从招聘筛选和业务面试两个角度，检查哪些经历值得保留、哪些表述需要补证、哪些问题面试时容易被追问。

## 一分钟体验

在仓库根目录打开 Codex，输入下面这段话即可试用，无需提供真实简历。

> 请读取 skills/prepare-for-job-interviews/SKILL.md 并按它的流程检查这段虚构经历。“活动覆盖 200 人，到场率大幅提升。”实际有 200 人报名、150 人签到，没有上期数据。应聘活动运营，请给出改写和一道追问。

**示例改写**　活动共收到 200 人报名，实际到场 150 人，到场率为 75%。

缺少上期数据时，保留当期结果就能说清项目规模。面试官还可能问如何处理重复签到。

## 安装到 Codex

下载或克隆本项目后，在仓库根目录运行以下命令。适用于 macOS 和 Linux，目标已存在时会停止复制。

```sh
skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_dir"
if [ ! -e "$skills_dir/prepare-for-job-interviews" ]; then
  cp -R skills/prepare-for-job-interviews "$skills_dir/"
else
  echo "已存在 prepare-for-job-interviews，请先检查本地版本"
fi
```

Windows 用户可将整个 `skills/prepare-for-job-interviews` 文件夹复制到 `%USERPROFILE%\.codex\skills`。如配置了 CODEX_HOME，请使用其下的 skills 目录。新建会话后用 `$prepare-for-job-interviews` 调用。

## 常用请求

| 场景 | 可以直接输入 |
| --- | --- |
| 简历诊断 | $prepare-for-job-interviews 从 HR 和面试官角度找出三处最需要改的原句，先不修改文件。 |
| 岗位匹配 | $prepare-for-job-interviews 对照附件 JD，区分已经满足、可以迁移和仍需核实的条件。 |
| 求职沟通 | $prepare-for-job-interviews 按这份 JD 写一条 120 字以内的 BOSS 招呼语，只给成稿。 |
| 面试演练 | $prepare-for-job-interviews 按简历逐题追问，等我答完再点评。 |
| 本地报告 | $prepare-for-job-interviews 生成一份离线 HTML 诊断报告，附原文、建议和追问。 |

## 辅助脚本

两个脚本仅使用 Python 3 标准库，可以单独运行。简历分析和文案生成由 AI 助手完成。PDF、截图识别和文档排版取决于宿主工具能力。

```sh
python3 skills/prepare-for-job-interviews/scripts/report.py examples/review.json demo.html
python3 skills/prepare-for-job-interviews/scripts/read_resume.py "private/resume.docx"
```

第一条命令可直接运行，用浏览器打开生成的 demo.html，点击追问查看准备建议。输出文件已存在时请换新文件名。第二条需自备 Word 文件，只提取正文和表格，无法判断视觉排版。

## 隐私和使用边界

脚本本身不联网。AI 助手处理附件时仍遵循所用平台的数据设置。脚本会遮盖部分联系方式，不能保证完整匿名。分享前请自行检查。真实材料请放在仓库外或 private/ 目录，勿提交个人简历和客户资料。

## 参考

工作流借鉴 [Lujie-Careerkit](https://github.com/Chozzc/Lujie-Careerkit)、[resume-skills](https://github.com/cabbage2000-lab/resume-skills) 和 [resume-jd-optimizer-cn](https://github.com/coinluu/resume-jd-optimizer-cn)。具体方法见 [诊断指南](skills/prepare-for-job-interviews/references/review.md)。
