# Nstdata Skills

[English](README.md)

用 Nstdata Crawl MCP 抓取单页或站内栏目、渲染动态内容，按需导出 Markdown、HTML、截图或 PDF。17 个可独立安装的技能将这些能力用于文档导出、跨区比价和 SEO 审查等任务。

[支持的能力](#支持的能力) · [接入云 MCP](#用一句话接入云托管-mcp) · [17 个技能](#技能目录) · [安装技能](#安装-skills)

<a id="功能"></a>

## 支持的能力

### 当前可用

| 能力 | Agent 可以做什么 |
| --- | --- |
| 单页抓取（Scrape） | 抓取指定 URL，可以同步获取结果，也可以异步提交后凭任务 ID 查询。对多个已知 URL，可逐个提交任务，在服务限额内并发抓取。 |
| 站点抓取（Site-Wide Crawl） | 从入口 URL 沿站内链接发现并抓取页面。用 `maxDepth`、`maxPages`、`includeUrls` 和 `excludeUrls` 限定深度、页数和 URL 范围，随后查看进度，按返回的游标分页读取结果。 |
| 站内链接发现 | 对已知页面请求 `links` 格式可提取该页链接。要发现站内页面，可从入口 URL 发起限定范围的站点抓取，再用 `nstdata_crawl_pages` 读取已抓取页面的 URL。 |
| 访问环境配置 | 指定代理出口国家或地区，自定义请求头，传入 Cookie 以读取当前会话有权访问的内容。 |
| 页面交互 | 提取前按顺序执行操作，例如点击展开商品规格、填写字段或滚动加载更多条目。 |
| 正文提取与清洗 | 用 `onlyMainContent` 提取正文，使用 `includeTags` 和 `excludeTags` 筛选 HTML 标签，用 `targetSelector` 选定区域，用 `removeSelectors` 移除广告或导航等元素。 |
| 多格式输出 | 可请求 Markdown、HTML、原始数据、链接列表、截图或 PDF。大结果可按返回的引用分块读取。页面元数据可包含标题、语言和 HTTP 状态码。 |
| 动态页面渲染 | 使用 `jsRender` 运行页面 JavaScript，等待指定时长或目标元素出现，再提取动态加载的内容。 |
| 任务调度与重试 | Crawl 平台按优先级调度并发任务、控制请求速率，并可自动重试临时网络故障。用 `timeout` 设置抓取超时。拿到任务 ID 后，用该 ID 查询进度，避免重复提交。 |

**云 MCP 工具说明。** 当前云端 Crawl MCP 暂无独立的 Map 工具（仅列出 URL，无需抓取页面），也暂无独立的 Search 工具（按关键词搜索全网网页）。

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

<a id="工作流目录"></a>

## 技能目录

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

## 安装 skills

### 已连云 MCP？一句话补装 17 个 skills

如果你已经能用 Nstdata Crawl MCP 抓取网页，把下面这段话复制到能运行终端命令的 Cursor、Claude Code 或 Codex 对话框里。全局安装后，当前用户的多个项目都能用。

```text
我已经连好了 Nstdata Crawl MCP。请按以下 README 中“免交互安装全部 17 个工作流”的命令补装。
https://github.com/nstdata-ai/nstdata-skills/blob/main/README_zh.md
把 --agent 设为我当前使用的客户端，直接执行全局安装，跳过接入引导，沿用现有连接和授权。
装完列出该客户端全局安装的技能，逐个核对这 17 个名称。
```

装好后，打开新对话，试试这个 SEO 检查。

```text
用 Nstdata 检查 https://www.sphinx-doc.org/en/master/tutorial/ 的标题、描述、H1 和 canonical，
再打开一个站内链接确认能否访问。列出页面证据，并说明哪些地方值得修改。
```

第一次使用云 MCP，可以先按[云 MCP 接入说明](#用一句话接入云托管-mcp)完成授权。

命令行安装需要 Git 和 **Node.js 22.20.0 或更高版本**，推荐 Node.js 24。下文以 Cursor 为例。使用 Codex 或 Claude Code 时，把每条命令里的 `--agent cursor` 换成 `--agent codex` 或 `--agent claude-code`。[安装器要求](https://github.com/vercel-labs/skills)

### 在终端自己选择

在能用键盘选择菜单的终端中运行下面的命令。这条命令会为当前用户全局安装，多个项目都可使用。只想装进一个项目时，先进入项目根目录，去掉 `--global`，若提示选择范围则选 **Project**。

```sh
npx skills add nstdata-ai/nstdata-skills --agent cursor --global
```

用方向键移动、空格勾选、回车确认。菜单共 **18 项**，包括 17 个工作流和 1 个接入引导 `nstdata-mcp-onboarding`。已经连上云 MCP 的用户可跳过接入引导。若安装器另外推荐 `find-skills`，只想安装已勾选内容时选 **No**。

### 让 AI 直接安装

把下面的话发给能运行终端命令的 AI。写清技能名、客户端和安装范围，AI 就可以直接运行对应命令。

> 请从 `nstdata-ai/nstdata-skills` 给当前项目的 Cursor 安装 `nstdata-web-scraping`。用 `--skill` 指定技能并加上 `--yes`，装完列出项目技能，确认能看到这个名字。沿用我现有的云 MCP 连接。

**只装到当前项目** · 在项目根目录运行以下两条命令。第二条的输出应包含 `nstdata-web-scraping`。

```sh
npx -y skills add nstdata-ai/nstdata-skills --agent cursor --skill nstdata-web-scraping -y
npx -y skills list --agent cursor
```

**全局安装** · 希望当前用户的多个项目都能使用时，安装和验证都加 `--global`。

```sh
npx -y skills add nstdata-ai/nstdata-skills --agent cursor --global --skill nstdata-web-scraping -y
npx -y skills list --agent cursor --global
```

要安装其他工作流，把 `nstdata-web-scraping` 换成目录里的技能名即可。前面的 `-y` 允许 `npx` 获取安装器，安装命令末尾的 `-y`（也可写作 `--yes`）确认安装指定技能。AI 无需打开交互菜单。

<details>
<summary>免交互安装全部 17 个工作流</summary>

这条 Shell 命令会给 Cursor 全局安装 17 个工作流。只安装到项目时，在项目根目录运行并去掉 `--global`。完成后用上方对应范围的列表命令核对名称。

```sh
npx -y skills add nstdata-ai/nstdata-skills --agent cursor --global --yes \
  --skill nstdata-web-scraping nstdata-build-crawl nstdata-read-docs \
  nstdata-docs-export nstdata-seo-audit nstdata-brand-assets \
  nstdata-regional-page-check nstdata-pricing-changes nstdata-product-scout \
  nstdata-news-coverage nstdata-changelog-digest nstdata-markets-and-filings \
  nstdata-video-transcripts nstdata-find-leads nstdata-business-contacts \
  nstdata-job-postings nstdata-store-locations
```

</details>

**手动复制 ZIP** · 这种方式无需 Node.js 或 Git。在 GitHub 选择 **Code → Download ZIP**，解压后将整个工作流目录连同脚本、素材复制到项目的 `.agents/skills/`（Codex、Cursor）或 `.claude/skills/`（Claude Code）。例如，Cursor 项目里应能找到 `.agents/skills/nstdata-web-scraping/SKILL.md`。

打开新对话，试试“用 Nstdata 把 https://example.com/ 读成 Markdown”。需要卸载时，使用[与安装范围对应的命令](#更新或移除)。

## 跨市场商品查价

用 Product Scout 比较同一商品在不同市场的售价，或查看同一市场里两个版本的差价。结果保留当地币种、查价时间和商店链接，支持下载英文交互式 HTML 报告。[安装与示例提示词](nstdata-product-scout/README_zh.md) · [黑五查价实例](examples/black-friday/Black-Friday-Price-Watch.md)

## 快速开始

### 1. 安装 Skill

按[安装步骤](#安装-skills)为你的客户端选择 `nstdata-web-scraping`，并核对已安装列表。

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

上述本地 MCP 服务（`1.0.5`）要求客户端能找到 `npx`，并使用 Node.js 22.x（至少 22.18.0）或 24.x。真实 Token 保存在受保护的本地客户端配置中，不提交版本控制。Claude Code 按其 [MCP 配置说明](https://code.claude.com/docs/en/mcp) 注册同一 stdio 服务。

### 3. 使用 Skill

打开新对话，用自然语言描述任务即可。在 Codex CLI 或 IDE 扩展里，也可以输入 `$nstdata-web-scraping`，或通过 `/skills` 选择技能。[Codex 调用说明](https://developers.openai.com/codex/skills/)

> 将 https://example.com/ 读取为 Markdown。只提交一次；若仅返回 Markdown 引用，使用结果读取工具读取正文。

Agent 使用实际注册的工具 schema，保留来源 URL 和部分结果，在有界工作流内自动接续已授权读取，不在每个检查点重复确认。安装 Skill 不会更新 MCP 服务或其读取限额。真实请求使用你的 Nstdata 账号额度。

## 更新或移除

更新单个技能时，按原来的客户端和范围重新运行指定技能名的安装命令。手动复制 ZIP 的用户可替换为新版目录，自定义内容请另行保存。[手动安装迁移说明](CONTRIBUTING.md#local-checkout)

**从当前项目卸载** · 在项目根目录执行，第二条命令的项目列表中应已没有该技能。

```sh
npx -y skills remove nstdata-web-scraping --agent cursor --yes
npx -y skills list --agent cursor
```

**卸载全局安装** · 执行后用全局列表确认该技能已移除。

```sh
npx -y skills remove nstdata-web-scraping --agent cursor --global --yes
npx -y skills list --agent cursor --global
```

## 客户端兼容性

Cursor 已验证标准安装和单页抓取／正文读取工作流。Claude Code 已验证安装，实际 Agent 工作流尚未验收。其他支持 Agent Skills 的客户端需自行配置 MCP 并验证。

## Claude Remote 插件

[Nstdata Crawl 插件](plugins/nstdata-crawl/README.md) 将 `nstdata-web-scraping` 和托管 OAuth 连接组合，
用于 Claude chat、Cowork 和 Claude Code。它复用同一套指令，需要有可用额度的 Nstdata 账号。
本地检出测试见[插件设置](CONTRIBUTING.md#claude-remote-plugin)。
请选择插件或单独配置的 Crawl 连接，避免重复工具。

[Cursor Skills](https://cursor.com/docs/skills) · [Claude Code Skills](https://code.claude.com/docs/en/skills) · [贡献说明](CONTRIBUTING.md) · [MIT 许可](LICENSE)
