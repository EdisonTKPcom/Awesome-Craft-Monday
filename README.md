<div align="center">

# Awesome Craft Monday [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.

<img src="assets/craft-monday.svg" alt="Pixel-art evening workshop with a window, a board of status columns and a small lamp, labelled CRAFT MONDAY" width="100%">

![Tools](https://img.shields.io/badge/tools-21-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-5-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-122.2k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Monday?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Monday/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Monday?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Monday/commits/main)

</div>

monday.com is a proprietary cloud work-management platform, and most of the tools here need a monday.com account to talk to its GraphQL API or apps framework. This list covers open-source tooling: official SDKs and CLIs, the apps framework and examples, MCP servers and agent plugins, integrations, and a short set of self-hosted board and project-management alternatives. Broader project-management alternatives also appear in Awesome Craft ClickUp. Wiki and workspace alternatives appear in Awesome Craft Notion and Awesome Craft SecondBrain. Descriptions come from each project's own README. Every GitHub entry below was checked on 2026-11-21.

## Contents

- [Dashboard](#dashboard)
- [Official SDKs and CLIs](#official-sdks-and-clis)
- [Apps framework and examples](#apps-framework-and-examples)
- [MCP servers and agent tools](#mcp-servers-and-agent-tools)
- [Integrations and community clients](#integrations-and-community-clients)
- [Self-hosted board and project alternatives](#self-hosted-board-and-project-alternatives)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">21</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">5</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">122.2k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">14.9k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">9/21</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">5</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-21. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-21. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-21. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">122.2k</span>) and combined forks (<span class="ev-est">14.9k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (21 of 21 entries for stars, 21 of 21 for forks).
- Pushed in the last 30 days (<span class="ev-est">9/21</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-22. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Plane</b></td><td>Self-hosted board and project alternatives</td><td align="right"><span class="ev-fact">62.9k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Focalboard</b></td><td>Self-hosted board and project alternatives</td><td align="right"><span class="ev-fact">26.6k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>WeKan</b></td><td>Self-hosted board and project alternatives</td><td align="right"><span class="ev-fact">21.2k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">4</td><td><b>Kanboard</b></td><td>Self-hosted board and project alternatives</td><td align="right"><span class="ev-fact">10.0k</span></td><td><code>███</code></td></tr>
<tr><td align="center">5</td><td><b>Vibe</b></td><td>Apps framework and examples</td><td align="right"><span class="ev-fact">694</span></td><td><code>█</code></td></tr>
<tr><td align="center">6</td><td><b>monday.com MCP</b></td><td>MCP servers and agent tools</td><td align="right"><span class="ev-fact">440</span></td><td><code>█</code></td></tr>
<tr><td align="center">7</td><td><b>Welcome Apps</b></td><td>Apps framework and examples</td><td align="right"><span class="ev-fact">127</span></td><td><code>█</code></td></tr>
<tr><td align="center">8</td><td><b>monday-sdk-js</b></td><td>Official SDKs and CLIs</td><td align="right"><span class="ev-fact">105</span></td><td><code>█</code></td></tr>
<tr><td align="center">9</td><td><b>monday</b></td><td>Integrations and community clients</td><td align="right"><span class="ev-fact">104</span></td><td><code>█</code></td></tr>
<tr><td align="center">10</td><td><b>monday-api-python-sdk</b></td><td>Official SDKs and CLIs</td><td align="right"><span class="ev-fact">26</span></td><td><code>█</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Official SDKs and CLIs" : 172
    "Apps framework and examples" : 845
    "MCP servers and agent tools" : 458
    "Integrations and community clients" : 106
    "Self-hosted board and project alternatives" : 120592
```

### Licences

![MIT](https://img.shields.io/badge/MIT-12-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-5-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-2-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-1-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with a monday.com account. Mixed-licence repositories, non-OSI licences and tools that need a paid plan are flagged in the entry text.

## Official SDKs and CLIs

Official monday.com client libraries and the apps CLI. They talk to the monday.com GraphQL API or the apps framework and need a monday.com account and an API token or app credentials.


- [Monday GraphQL SDKs](https://github.com/mondaycom/monday-graphql-api) - A monorepo of official monday.com GraphQL SDK packages, including the API client, types and a typed-environment setup package. GitHub reports no standard SPDX licence, and no licence file was found in the repository root. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-graphql-api?style=flat-square&label=%E2%AD%90)
- [monday-api-python-sdk](https://github.com/mondaycom/monday-api-python-sdk) - A Python SDK for interacting with monday.com's GraphQL API. GitHub reports no standard SPDX licence; the tree contains monday.com Developer Terms rather than an OSI licence. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-api-python-sdk?style=flat-square&label=%E2%AD%90)
- [monday-apps-cli](https://github.com/mondaycom/monday-apps-cli) - A monday.com CLI for monday apps management, published as @mondaycom/apps-cli and invoked as mapps. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-apps-cli?style=flat-square&label=%E2%AD%90)
- [monday-sdk-js](https://github.com/mondaycom/monday-sdk-js) - The monday.com Apps framework SDK for JavaScript, a toolset for application developers to build features on the monday.com Work OS platform, including a GraphQL client and board views and dashboard widgets. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-sdk-js?style=flat-square&label=%E2%AD%90)
- [monday-sdk-ruby](https://github.com/mondaycom/monday-sdk-ruby) - A Ruby SDK for developing over the monday.com platform. This snapshot last saw a push on 2020-03-23. Stale: last push 2023-12-01, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-sdk-ruby?style=flat-square&label=%E2%AD%90)

## Apps framework and examples

SDKs, UI packages and sample apps for building monday.com marketplace or monday-code applications.


- [apps-sdk](https://github.com/mondaycom/apps-sdk) - An SDK for monday-code capabilities, including storage, secure storage, environment-variable management and logging. ![Stars](https://img.shields.io/github/stars/mondaycom/apps-sdk?style=flat-square&label=%E2%AD%90)
- [Kitchen sink sample app](https://github.com/mondaycom/monday-kitchen-sink) - A sample app with examples of functionality needed when building a monday app, including how the apps framework works and code snippets. This repository is a fork. This snapshot last saw a push on 2025-05-22. Stale: last push 2025-05-22, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-kitchen-sink?style=flat-square&label=%E2%AD%90)
- [monday-code-python-sdk](https://github.com/mondaycom/monday-code-python-sdk) - The Python package for monday-code, installable as monday-code. GitHub reports no standard SPDX licence, and no licence file was found in the repository root. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-code-python-sdk?style=flat-square&label=%E2%AD%90)
- [monday-code-quickstarts](https://github.com/mondaycom/monday-code-quickstarts) - Bare-bones Hello World samples for the server technologies supported in monday-code. GitHub reports no standard SPDX licence, and no licence file was found in the repository root. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-code-quickstarts?style=flat-square&label=%E2%AD%90)
- [Vibe](https://github.com/mondaycom/vibe) - Official monday.com UI resources for application development in React.js, a collection of packages with components, styles and guidelines. GitHub reports no standard SPDX licence, and no licence file was found in the repository root. ![Stars](https://img.shields.io/github/stars/mondaycom/vibe?style=flat-square&label=%E2%AD%90)
- [Welcome Apps](https://github.com/mondaycom/welcome-apps) - A collection of example monday.com apps, and a starting point for building your own application on the monday.com platform. ![Stars](https://img.shields.io/github/stars/mondaycom/welcome-apps?style=flat-square&label=%E2%AD%90)

## MCP servers and agent tools

Official MCP servers, agent skills and coding-tool plugins that let an assistant work with monday.com boards, items, docs and forms.


- [Agentic monday.com](https://github.com/mondaycom/agentic-monday) - A Claude Code plugin marketplace for building on monday.com. GitHub reports no standard SPDX licence, and no licence file was found in the repository root. ![Stars](https://img.shields.io/github/stars/mondaycom/agentic-monday?style=flat-square&label=%E2%AD%90)
- [monday.com Agent Skills](https://github.com/mondaycom/skills) - Official agent skills for monday.com that equip a skills-compatible agent to manage boards, items, docs and forms, including column formatting and board structure. The skills run through the monday.com Platform MCP. ![Stars](https://img.shields.io/github/stars/mondaycom/skills?style=flat-square&label=%E2%AD%90)
- [monday.com for Claude Cowork](https://github.com/mondaycom/monday-claude-cowork-plugin) - The official monday.com plugin for Claude Cowork, for managing boards, items, docs and forms from Cowork conversations. ![Stars](https://img.shields.io/github/stars/mondaycom/monday-claude-cowork-plugin?style=flat-square&label=%E2%AD%90)
- [monday.com MCP](https://github.com/mondaycom/mcp) - monday.com's open framework for connecting agents into the work OS, giving them secure access to structured data, tools to take action, and the context needed to make decisions. ![Stars](https://img.shields.io/github/stars/mondaycom/mcp?style=flat-square&label=%E2%AD%90)

## Integrations and community clients

Official integration packages and a community API client. The official Python GraphQL SDK is listed under Official SDKs and CLIs.


- [monday](https://github.com/ProdPerfect/monday) - A community monday.com Python client library. An official GraphQL Python SDK is also listed above. ![Stars](https://img.shields.io/github/stars/ProdPerfect/monday?style=flat-square&label=%E2%AD%90)
- [Official monday.com node for n8n](https://github.com/mondaycom/n8n-nodes-monday) - The official monday.com community node for n8n, used to automate boards, items, updates, webhooks and custom agent interactions. The package is pre-1.0 and actively developed. ![Stars](https://img.shields.io/github/stars/mondaycom/n8n-nodes-monday?style=flat-square&label=%E2%AD%90)

## Self-hosted board and project alternatives

Open-source, self-hostable board and project-management tools. monday.com itself is not self-hosted. Further project-management alternatives, including Huly, OpenProject, Taiga, Vikunja, Leantime and Planka, are listed in Awesome Craft ClickUp. Wiki and workspace alternatives such as AppFlowy, AFFiNE, Outline and Docmost are listed in Awesome Craft Notion and also appear in Awesome Craft SecondBrain.


- [Focalboard](https://github.com/mattermost-community/focalboard) - An open-source, self-hosted alternative to Trello, Notion and Asana. GitHub reports no standard SPDX licence; the licence file licenses Mattermost-produced compiled binaries under MIT, the source under AGPL-3.0 (with Apache-2.0 for admin tools and configuration files) and offers a commercial licence. This snapshot last saw a push on 2025-06-11. Further project-management alternatives are listed in Awesome Craft ClickUp. ![Stars](https://img.shields.io/github/stars/mattermost-community/focalboard?style=flat-square&label=%E2%AD%90)
- [Kanboard](https://github.com/kanboard/kanboard) - Kanban project management software. The README states that the application is in maintenance mode: the author is not actively developing major new features, while community contributions and regular releases continue. ![Stars](https://img.shields.io/github/stars/kanboard/kanboard?style=flat-square&label=%E2%AD%90)
- [Plane](https://github.com/makeplane/plane) - An open-source project management tool presented as an alternative to Jira, Linear, monday.com and ClickUp. Also listed in Awesome Craft ClickUp. ![Stars](https://img.shields.io/github/stars/makeplane/plane?style=flat-square&label=%E2%AD%90)
- [WeKan](https://github.com/wekan/wekan) - A FLOSS collaborative kanban board application. The README states that the software is MIT-licensed and can be self-hosted. ![Stars](https://img.shields.io/github/stars/wekan/wekan?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Monday&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Monday&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
