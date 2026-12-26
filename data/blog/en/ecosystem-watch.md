---
title: AI Ecosystem Watch
genre: ai
---

A recurring, cumulative note on where new AI models, agentic CLI harnesses, MCP servers/connectors, and extensions get published — scoped to this environment (Arch Linux/Hyprland, Neovim+lazy.nvim, Zsh, foot, fcitx5, espanso) rather than a general AI-news digest. Updated by `/scan-ecosystem`. Entries append; nothing is deleted or silently overwritten. Source tiers: **official** (vendor's own channel), **community** (individual/OSS maintainer), **aggregator** (indexes many sources), **speculative** (unverified/rumor).

Last scan: 2026-09-30

## 1 Foundation Models

### 2026-09-30
- **Official, per-lab**: [Anthropic Newsroom](https://www.anthropic.com/news) (blog + API changelog + model card, three-point pattern repeated at OpenAI/Google DeepMind/Meta/Mistral/xAI/DeepSeek/Qwen). [official]
- **Lineage trackers (community)**: [hidekazu-konishi.com Claude timeline](https://hidekazu-konishi.com/entry/anthropic_claude_model_release_timeline.html), [same author's open-weights timeline](https://hidekazu-konishi.com/entry/open_weights_llm_release_history_and_timeline.html) (Llama/Mistral/Qwen/DeepSeek/gpt-oss). [community]
- **Cross-lab trackers (aggregator)**: [llm-stats.com/llm-updates](https://llm-stats.com/llm-updates), [Evertune AI Model Tracker](https://www.evertune.ai/resources/ai-model-tracker), [LLM Gateway Timeline](https://llmgateway.io/timeline), [Price Per Token](https://pricepertoken.com/news/model-releases). [aggregator]
- **Weight distribution**: Hugging Face (Organizations/Trending) is the de facto center; community quantizers [bartowski](https://huggingface.co/blog/bartowski/llama4-scout-off) and [unsloth](https://huggingface.co/unsloth) — relevant to this environment because Ollama/LM Studio-compatible GGUF quants can run locally. [community]
- **Local-run catalogs**: Ollama library, LM Studio catalog — both directly usable on this machine. [aggregator]
- **Cross-provider API**: [OpenRouter](https://openrouter.ai/) (400+ models, 60+ providers, unified API). [aggregator]
- **Earliest signal**: [LMArena](https://arena.ai/) (formerly LMSYS Chatbot Arena) — anonymous new models often appear here before an official announcement. [aggregator]
- Not verified this pass: r/LocalLLaMA, lab Discords, vLLM/SGLang model-support PRs as an early-signal channel — plausible but not source-confirmed.

## 2 Agentic CLI Harnesses

### 2026-09-30
- **opencode** — SST, OSS terminal coding agent. Site: [opencode.ai](https://opencode.ai/); repo `opencode-ai/opencode`, 165k+ stars, MIT. Distributed via curl/npm/Homebrew/Scoop/Chocolatey. [official]
- **antigravity-cli** — Google's successor to the free Gemini CLI tier (retired 2026-06-18), announced at Google I/O 2026 as Antigravity 2.0's CLI. Blog: [antigravity.google/blog](https://antigravity.google/blog/google-io-2026), [Google Developers Blog announcement](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/). [official]
- **pi agent** — built by Mario Zechner, moved to **Earendil Works** in 2026-05; repo `earendil-works/pi` (formerly pi-mono), 110k+ stars, 20+ provider support. [official/community]
- **Claude Code** — `github.com/anthropics/claude-code` (Releases); AUR package `claude-code` exists but does not auto-update (`yay -Syu` required — relevant, this user is on Arch); npm distribution deprecated in favor of the native installer. At v2.1.283 as of 2026-09-28. [official]
- **Codex CLI** — OpenAI official, v0.157.1 confirmed to exist; exact distribution channel details not yet pulled.
- **Curation**: [bradagi/awesome-cli-coding-agents](https://github.com/bradagi/awesome-cli-coding-agents) — cross-tool list including Pi, opencode, Aider, Goose, Claude Code, Codex, Gemini CLI. [community]
- **Benchmark**: [Terminal-Bench](https://tbench.ai) — v2.1 saturated (9 models at 87–92%), moved to v4.0 (66 tasks); as of 2026-09-22, top is Codex+GPT-6 Astra (58.2%), Claude Code+Fable 5.1 (57.9%). [aggregator]
- **Update tracking**: [claudeupdates.dev](https://www.claudeupdates.dev/) — unofficial but has RSS/search. [community]
- Not yet confirmed: individual official channels for Cursor CLI, Cline, Aider, Continue.dev, Windsurf; AUR availability beyond Claude Code.

## 3 MCP Servers & Connectors

### 2026-09-30
- **Official registry**: [registry.modelcontextprotocol.io](https://registry.modelcontextprotocol.io/) (repo `modelcontextprotocol/registry`) — metadata-only meta-registry; actual packages live on npm/PyPI/container registries. Anthropic donated MCP itself to the new **Agentic AI Foundation** in 2026, which now governs it ([announcement](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)). Official reference servers: `github.com/modelcontextprotocol/servers`. [official]
- **Docker MCP Catalog/Toolkit** — Docker-run, 300+ "verified" servers as signed container images with provenance; browsable inside Docker Desktop; multi-client (Claude, Cursor, etc.). Comparatively high trust due to signing. [official-vendor]
- **Claude Connectors Directory** — `claude.com/connectors`, managed at `claude.ai/settings/connectors`; ~3,044 combined verified + community entries as of 2026-09, 39 pending vendor verification. Cross-surface (claude.ai/Desktop/Mobile/Code/Cowork). [official]
- **Other meta-registries**: Smithery.ai (npm-CLI-first, 7,000+ servers, closest analog to Docker Hub for MCP), Glama.ai (21,586 servers indexed daily; co-maintained metadata feed involving Anthropic/GitHub/PulseMCP/Microsoft), mcp.so, PulseMCP. [aggregator]
- **Package-ecosystem distribution**: npm/PyPI packages named loosely as `<name>-mcp` or `mcp-server-<name>`; no enforced naming convention. Combined estimate across the four main registries: ~9,400+ as of mid-2026 ([bex.co estimate](https://bex.co/blog/2026/07/10/mcp-registry-discoverability-trust)) — estimates vary widely (9,652–36,550 seen across sources) due to version duplication and unclear provenance. [community/aggregator, low precision]
- Not yet checked: this repo's currently configured MCP servers against the above directories for overlap/gaps — do this comparison on the first real `/scan-ecosystem` run.
- Not found this pass: ChatGPT connector directory, Microsoft Copilot Studio connector list.

## 4 Extensions (browser / editor / shell / IME / WM)

### 2026-09-30
- **Browser**: Chrome Web Store, Mozilla AMO — both vendor-official, the only ones worth trusting; unofficial archive/alternative stores exist but are security-risk territory, not recommended. [official]
- **Neovim** (this environment's editor): [dotfyle.com](https://dotfyle.com/) — community-run, indexes 1000+ plugins daily from real user configs, ranks by actual usage. This is the one genuinely independent (non-GitHub-hosted-discovery) layer for Neovim. `awesome-neovim` is a GitHub curation list, not a separate registry. [community]
- **VSCodium-family**: [Open VSX Registry](https://open-vsx.org/) — Eclipse Foundation, independent of Microsoft's Marketplace ToS. Not directly relevant (this user runs Neovim, not VS Code) but noted for completeness. [official]
- **Zsh**: no dedicated non-GitHub registry found; oh-my-zsh plugin list, zinit, awesome-zsh-plugins are all GitHub-hosted curation. [community, GitHub-only]
- **espanso**: [Espanso Hub](https://hub.espanso.org/) has an independent search UI, but the underlying package repo is `github.com/espanso/hub` — UI layer only, not a separate hosting backend. [community, GitHub-backed]
- **fcitx5**: themes/dictionaries are GitHub-distributed (e.g. `catppuccin/fcitx5`); no dedicated registry found.
- **Hyprland/Waybar**: [ML4W](https://ml4w.com/) has its own site, but underlying dotfiles repos are on GitHub; a Hyprland dotfiles example was found on Codeberg (`codeberg.org/hidayry/hyprland-dotfiles`), showing GitHub-alternative hosting exists case-by-case, but no dedicated gallery/marketplace site was found.
- **Bottom line for this pass**: dotfyle.com (Neovim) is the standout non-GitHub discovery layer actually relevant to this stack. Zsh/fcitx5/Hyprland/Waybar remain effectively GitHub-only.

## Candidate Actions

- [ ] Cross-check this repo's configured MCP servers (`.mcp.json` / settings) against the Claude Connectors Directory and Docker MCP Catalog for overlap or gaps — not yet done.
- [ ] Confirm whether the AUR `claude-code` package is worth tracking for auto-update, or whether the native installer should be the source of truth on this machine — not yet decided.
- [ ] No installs, config edits, or MCP additions have been made from this note. All items above are proposals only.

## Scan Log

| Date | Categories covered | Notes |
| --- | --- | --- |
| 2026-09-30 | Models, Harnesses, MCP & Connectors, Extensions | Seed scan — first population of this note, from the research already done in this session. |
