# Nstdata Skills

[English](README.md)

用自然语言调用 Nstdata Crawl MCP，读取网页、追踪竞品套餐、核对财报或审查网站 SEO。下方 17 个工作流均可单独安装。

## 已连上云 MCP？手动补装 skills

如果 Agent 已能通过 `https://mcp.nstdata.io/crawl` 抓取网页，就可以直接补装。连接云 MCP 提供抓取工具，安装 skills 会让 Agent 学会使用这些工具完成具体任务。沿用当前连接和授权即可。

在装有 Node.js 24 和 Git 的电脑上运行以下命令，为当前用户的 Codex **按需选择**工作流。已经连上 MCP 的用户可以跳过安装器中的 `nstdata-mcp-onboarding`。

```sh
npx skills add nstdata-ai/nstdata-skills --agent codex --global
```

Cursor 用户将 `--agent codex` 换成 `--agent cursor`，Claude Code 用户换成 `--agent claude-code`。只在当前项目使用时，在该项目目录运行并去掉 `--global`。

**只补一个 skill** 时，可以按名称安装。下面以 SEO 检查为例。

```sh
npx skills add nstdata-ai/nstdata-skills --agent codex --global --skill nstdata-seo-audit --yes
```

<details>
<summary>一次安装全部 17 个工作流</summary>

```sh
npx skills add nstdata-ai/nstdata-skills --agent codex --global --yes \
  --skill nstdata-web-scraping nstdata-build-crawl nstdata-read-docs \
  nstdata-docs-export nstdata-seo-audit nstdata-brand-assets \
  nstdata-regional-page-check nstdata-pricing-changes nstdata-product-scout \
  nstdata-news-coverage nstdata-changelog-digest nstdata-markets-and-filings \
  nstdata-video-transcripts nstdata-find-leads nstdata-business-contacts \
  nstdata-job-postings nstdata-store-locations
```

</details>

也可手动复制文件。在 GitHub 选择 **Code → Download ZIP**，解压后把需要的整个 `nstdata-…/` 工作流目录（含 `SKILL.md`、随附脚本和素材）复制到项目中。Codex 和 Cursor 使用 `.agents/skills/`，Claude Code 使用 `.claude/skills/`。

开一个新对话，输入“用 Nstdata 检查 https://example.com/ 的标题、描述和 H1，附上页面证据。” 需要以后新增的工作流时，重新打开选择器。

## 工作流目录

### 网页与开发文档

| Skill | 用途 |
| --- | --- |
| [nstdata-web-scraping](nstdata-web-scraping/SKILL.md) | 读取单页 Markdown 或抓取指定栏目，可凭任务 ID 接续。 |
| [nstdata-build-crawl](nstdata-build-crawl/SKILL.md) | 为应用接入 URL 转 Markdown，处理异步任务和长正文续读。 |
| [nstdata-read-docs](nstdata-read-docs/SKILL.md) | 从指定版本的官方文档查参数、代码示例和原文。 |
| [nstdata-docs-export](nstdata-docs-export/SKILL.md) | 把文档栏目导出为本地 Markdown，并附原始页面清单。 |

### 网站检查与产品对比

| Skill | 用途 |
| --- | --- |
| [nstdata-seo-audit](nstdata-seo-audit/SKILL.md) | 检查标题、描述、H1、canonical 和站内链接，给出逐页证据和修改建议。 |
| [nstdata-brand-assets](nstdata-brand-assets/SKILL.md) | 从企业官网提取 Logo、配色和字体，保留素材出处。 |
| [nstdata-regional-page-check](nstdata-regional-page-check/SKILL.md) | 对比同一网址在不同市场展示的语言、货币和优惠。 |
| [nstdata-pricing-changes](nstdata-pricing-changes/SKILL.md) | 保存 SaaS 定价基线，复查时逐项对比套餐价格和额度。 |
| [nstdata-product-scout](nstdata-product-scout/SKILL.md) | 比较商品版本或不同地区的售价，下载 HTML 比价报告。 |

### 新闻、产品更新与财报

| Skill | 用途 |
| --- | --- |
| [nstdata-news-coverage](nstdata-news-coverage/SKILL.md) | 汇总指定时段的新闻，按日期排序、去重并附原文。 |
| [nstdata-changelog-digest](nstdata-changelog-digest/SKILL.md) | 从官方更新日志整理指定时段的版本变化和影响。 |
| [nstdata-markets-and-filings](nstdata-markets-and-filings/SKILL.md) | 用同季度的官方财报比较营收、净利润和同比变化。 |
| [nstdata-video-transcripts](nstdata-video-transcripts/SKILL.md) | 从已发布的逐字稿中定位原话，在有时间信息时附上时间点。 |

### 公司、招聘与门店

| Skill | 用途 |
| --- | --- |
| [nstdata-find-leads](nstdata-find-leads/SKILL.md) | 从目标公司官网查找具名负责人、职位和已公开的商务联系渠道。 |
| [nstdata-business-contacts](nstdata-business-contacts/SKILL.md) | 查找销售、合作或媒体团队公开的邮箱、电话或联系表单。 |
| [nstdata-job-postings](nstdata-job-postings/SKILL.md) | 按岗位和地点筛选招聘信息，到职位详情核对远程办公条件。 |
| [nstdata-store-locations](nstdata-store-locations/SKILL.md) | 按城市列出品牌门店的地址、营业时间和官网标注的节假日例外。 |

## 跨市场商品查价

用 Product Scout 比较同一商品在不同市场的售价，或查看同一市场里两个版本的差价。结果保留当地币种、查价时间和商店链接，支持下载英文交互式 HTML 报告。[安装与示例提示词](nstdata-product-scout/README.md) · [黑五查价实例](examples/black-friday/Black-Friday-Price-Watch.md)

## 用一句话接入云托管 MCP

复制下面这句话到你正在使用的 Agent：

```text
请按下面的说明在当前客户端接入 Nstdata Crawl MCP：
https://raw.githubusercontent.com/nstdata-ai/nstdata-skills/main/nstdata-mcp-onboarding/SKILL.md
```

[接入 Skill](nstdata-mcp-onboarding/SKILL.md) 会指导 Agent 添加云托管 MCP 并检查工具是否可用。浏览器打开 Nstdata 授权页后，按提示登录账号，确认 **Billing workspace**（本次抓取消耗额度的工作区），再点击 **Authorize and return** 返回客户端。账号授权无需填写 API Key。已有 Crawl API Key 的用户也可以在同一页选择 **Use an existing API Key**。

也可以在终端运行下面的命令查看接入说明。

```sh
curl -fsSL https://github.com/nstdata-ai/nstdata-skills/raw/main/nstdata-mcp-onboarding/SKILL.md
```

这条终端命令会显示说明。接入后，日常抓取和任务接续可使用 [`nstdata-web-scraping`](nstdata-web-scraping/SKILL.md)。

## 功能

| 工作流 | 行为 |
|---|---|
| 单页抓取 | 只提交一次，读取 Markdown 等所需内容。 |
| 异步任务接续 | 使用已有任务 ID 继续查询，不重复提交。 |
| 有界整站抓取 | 在授权范围内收集页面，沿实际返回的游标分页。 |
| 引用正文读取 | 分块读取返回的引用，明确标注部分内容和服务截断。 |

Skill 提供操作指令，复用你已配置的 Nstdata MCP 和已有授权；不安装服务，也不提供 API 凭据。

## 快速开始

下面的安装命令需要 Node.js 24 和 Git。使用 Skill 需要支持 Agent Skills 的客户端，以及已授权的 Nstdata Crawl MCP 连接。

### 1. 安装 Skill

在实际使用 Skill 的项目中运行：

```sh
npx skills add nstdata-ai/nstdata-skills --skill nstdata-web-scraping --agent cursor --yes
```

Claude Code 将 `--agent cursor` 替换为 `--agent claude-code`。标准 [skills CLI](https://github.com/vercel-labs/skills) 将所选 Skill 安装到当前项目：Cursor 从 `.agents/skills/` 发现 Skill，Claude Code 使用 `.claude/skills/`。

### 2. 连接 Nstdata MCP

已有 Crawl MCP 配置可直接复用。使用托管 Crawl 时，通过 Streamable HTTP 连接 `https://mcp.nstdata.io/crawl` 并完成 OAuth 授权，具体见[远程接入指南](https://github.com/nstdata-ai/nstdata-mcp-server/blob/main/docs/remote_zh.md)。远程使用无需启动本地 MCP 进程。

使用本地服务时，将以下条目加入 Cursor 项目的 `.cursor/mcp.json`，保留其他已有条目：

```json
{
  "mcpServers": {
    "nstdata": {
      "command": "npx",
      "args": ["--yes", "@nstdata-ai/mcp-server@1.0.5"],
      "env": {
        "NSTDATA_MODULES": "crawl",
        "NSTDATA_API_TOKEN": "YOUR_CRAWL_API_TOKEN"
      }
    }
  }
}
```

客户端需能找到 Node.js 24 和 `npx`。真实 Token 保存在受保护的本地客户端配置中，不提交版本控制。Claude Code 按其 [MCP 配置说明](https://code.claude.com/docs/en/mcp) 注册同一 stdio 服务。

### 3. 使用 Skill

开启新的客户端对话，选择 `/nstdata-web-scraping`，例如：

> 将 https://example.com/ 读取为 Markdown。只提交一次；若仅返回 Markdown 引用，使用结果读取工具读取正文。

Agent 使用实际注册的工具 schema，保留来源 URL 和部分结果，在有界工作流内自动接续已授权读取，不在每个检查点重复确认。安装 Skill 不会更新 MCP 服务或其读取限额。真实请求使用你的 Nstdata 账号额度。

## 更新或移除

重新执行安装命令即可更新。自定义修改保留在 Skill 目录之外；旧手动副本的处理见[迁移说明](CONTRIBUTING.md#local-checkout)。

从当前项目移除该 Skill 的安装：

```sh
npx skills remove nstdata-web-scraping --yes
```

保留其他 Skill 和 MCP 配置。

## 客户端兼容性

Cursor 已验证标准安装和单页抓取／正文读取工作流。Claude Code 已验证安装，实际 Agent 工作流尚未验收。其他支持 Agent Skills 的客户端需自行配置 MCP 并验证。

## Claude Remote 插件

[Nstdata Crawl 插件](plugins/nstdata-crawl/README.md) 将 `nstdata-web-scraping` 和托管 OAuth 连接组合，
用于 Claude chat、Cowork 和 Claude Code。它复用同一套指令，需要有可用额度的 Nstdata 账号。
本地检出测试见[插件设置](CONTRIBUTING.md#claude-remote-plugin)。
请选择插件或单独配置的 Crawl 连接，避免重复工具。

[Cursor Skills](https://cursor.com/docs/skills) · [Claude Code Skills](https://code.claude.com/docs/en/skills) · [贡献说明](CONTRIBUTING.md) · [MIT 许可](LICENSE)
