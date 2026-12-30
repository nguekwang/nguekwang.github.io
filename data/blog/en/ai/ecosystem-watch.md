---
title: AIエコシステム・ウォッチ
genre: ai
---

新しいAIモデル、エージェント型CLIハーネス、MCPサーバー／コネクタ、拡張機能がどこで公開されるかについての、定期的かつ累積的な記録である。一般的なAIニュースのダイジェストではなく、本環境（Arch Linux/Hyprland、Neovim+lazy.nvim、Zsh、foot、fcitx5、espanso）に範囲を限定している。`/scan-ecosystem`によって更新される。項目は追記され、削除や無断の上書きは行わない。情報源の区分：**公式**（ベンダー自身のチャネル）、**コミュニティ**（個人／OSSメンテナー）、**アグリゲーター**（多数の情報源を索引化）、**推測**（未検証／噂）。

最終スキャン：2026-09-30

## 1 基盤モデル

### 2026-09-30
- **公式（ラボ別）**：[Anthropic Newsroom](https://www.anthropic.com/news)（ブログ＋API変更履歴＋モデルカードという3点構成のパターンが、OpenAI/Google DeepMind/Meta/Mistral/xAI/DeepSeek/Qwenでも繰り返される）。［公式］
- **系譜トラッカー（コミュニティ）**：[hidekazu-konishi.comのClaudeタイムライン](https://hidekazu-konishi.com/entry/anthropic_claude_model_release_timeline.html)、[同著者によるオープンウェイトのタイムライン](https://hidekazu-konishi.com/entry/open_weights_llm_release_history_and_timeline.html)（Llama/Mistral/Qwen/DeepSeek/gpt-oss）。［コミュニティ］
- **ラボ横断トラッカー（アグリゲーター）**：[llm-stats.com/llm-updates](https://llm-stats.com/llm-updates)、[Evertune AI Model Tracker](https://www.evertune.ai/resources/ai-model-tracker)、[LLM Gateway Timeline](https://llmgateway.io/timeline)、[Price Per Token](https://pricepertoken.com/news/model-releases)。［アグリゲーター］
- **重みの配布**：Hugging Face（Organizations/Trending）が事実上の中心である。コミュニティの量子化作成者として[bartowski](https://huggingface.co/blog/bartowski/llama4-scout-off)と[unsloth](https://huggingface.co/unsloth)がいる。Ollama/LM Studio互換のGGUF量子化モデルをローカルで実行できるため、本環境に関係する。［コミュニティ］
- **ローカル実行用カタログ**：Ollamaライブラリ、LM Studioカタログ。いずれも本マシンで直接利用可能である。［アグリゲーター］
- **プロバイダー横断API**：[OpenRouter](https://openrouter.ai/)（400以上のモデル、60以上のプロバイダー、統一API）。［アグリゲーター］
- **最も早いシグナル**：[LMArena](https://arena.ai/)（旧LMSYS Chatbot Arena）。匿名の新モデルが公式発表前にここに現れることが多い。［アグリゲーター］
- 今回は未検証：r/LocalLLaMA、各ラボのDiscord、早期シグナルのチャネルとしてのvLLM/SGLangのモデル対応PR。妥当と思われるが、情報源による確認は取れていない。

## 2 エージェント型CLIハーネス

### 2026-09-30
- **opencode**：SSTによるOSSのターミナル向けコーディングエージェント。サイト：[opencode.ai](https://opencode.ai/)。リポジトリは`opencode-ai/opencode`、スター数16.5万以上、MITライセンス。curl/npm/Homebrew/Scoop/Chocolateyで配布されている。［公式］
- **antigravity-cli**：Gemini CLIの無料枠（2026年6月18日に提供終了）の後継となるGoogleのツールであり、Google I/O 2026においてAntigravity 2.0のCLIとして発表された。ブログ：[antigravity.google/blog](https://antigravity.google/blog/google-io-2026)、[Google Developers Blogでの発表](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)。［公式］
- **pi agent**：Mario Zechnerが開発し、2026年5月に**Earendil Works**へ移管された。リポジトリは`earendil-works/pi`（旧pi-mono）、スター数11万以上、20以上のプロバイダーに対応。［公式／コミュニティ］
- **Claude Code**：`github.com/anthropics/claude-code`（Releases）。AURパッケージ`claude-code`は存在するが、自動更新されない（`yay -Syu`が必要。本ユーザーはArchを使用しているため関係する）。npmによる配布は非推奨となり、ネイティブインストーラーに置き換えられた。2026年9月28日時点でv2.1.283。［公式］
- **Codex CLI**：OpenAI公式。v0.157.1の存在は確認済みであるが、正確な配布チャネルの詳細はまだ取得していない。
- **キュレーション**：[bradagi/awesome-cli-coding-agents](https://github.com/bradagi/awesome-cli-coding-agents)。Pi、opencode、Aider、Goose、Claude Code、Codex、Gemini CLIを含むツール横断のリスト。［コミュニティ］
- **ベンチマーク**：[Terminal-Bench](https://tbench.ai)。v2.1は飽和状態（9モデルが87〜92%）となり、v4.0（66タスク）へ移行した。2026年9月22日時点の上位はCodex+GPT-6 Astra（58.2%）、Claude Code+Fable 5.1（57.9%）である。［アグリゲーター］
- **更新の追跡**：[claudeupdates.dev](https://www.claudeupdates.dev/)。非公式であるが、RSS／検索機能を備える。［コミュニティ］
- 未確認：Cursor CLI、Cline、Aider、Continue.dev、Windsurfの各公式チャネル、およびClaude Code以外のAURでの入手可能性。

## 3 MCPサーバーとコネクタ

### 2026-09-30
- **公式レジストリ**：[registry.modelcontextprotocol.io](https://registry.modelcontextprotocol.io/)（リポジトリ`modelcontextprotocol/registry`）。メタデータのみを扱うメタレジストリであり、実際のパッケージはnpm/PyPI/コンテナレジストリに置かれる。Anthropicは2026年にMCP自体を新設の**Agentic AI Foundation**に寄贈し、現在は同財団が管理している（[発表](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)）。公式リファレンスサーバー：`github.com/modelcontextprotocol/servers`。［公式］
- **Docker MCP Catalog/Toolkit**：Dockerが運営。300以上の「検証済み」サーバーを、来歴情報付きの署名済みコンテナイメージとして提供している。Docker Desktop内で閲覧可能であり、複数のクライアント（Claude、Cursorなど）に対応する。署名があるため、信頼性は比較的高い。［公式ベンダー］
- **Claude Connectors Directory**：`claude.com/connectors`。管理は`claude.ai/settings/connectors`で行う。2026年9月時点で検証済みとコミュニティの項目が合計約3,044件あり、39件がベンダーによる検証待ちである。複数のサーフェス（claude.ai/Desktop/Mobile/Code/Cowork）にまたがる。［公式］
- **その他のメタレジストリ**：Smithery.ai（npm CLI優先、7,000以上のサーバー、MCP版Docker Hubに最も近い存在）、Glama.ai（21,586のサーバーを毎日索引化。Anthropic/GitHub/PulseMCP/Microsoftが関与する共同管理のメタデータフィード）、mcp.so、PulseMCP。［アグリゲーター］
- **パッケージエコシステムでの配布**：npm/PyPIのパッケージは`<name>-mcp`または`mcp-server-<name>`のように緩やかに命名されており、強制される命名規則はない。主要4レジストリを合わせた推計は、2026年半ば時点で約9,400以上である（[bex.coによる推計](https://bex.co/blog/2026/07/10/mcp-registry-discoverability-trust)）。ただし、バージョンの重複や来歴の不明確さにより、推計値には大きなばらつきがある（情報源により9,652〜36,550）。［コミュニティ／アグリゲーター、精度低］
- 未確認：本リポジトリで現在設定しているMCPサーバーと上記ディレクトリとの重複・不足の照合。最初の本格的な`/scan-ecosystem`実行時に行うこと。
- 今回見つからなかったもの：ChatGPTのコネクタディレクトリ、Microsoft Copilot Studioのコネクタ一覧。

## 4 拡張機能（ブラウザ／エディタ／シェル／IME／WM）

### 2026-09-30
- **ブラウザ**：Chrome Web Store、Mozilla AMO。いずれもベンダー公式であり、信頼に値するのはこの2つのみである。非公式のアーカイブや代替ストアも存在するが、セキュリティリスクのある領域であり、推奨しない。［公式］
- **Neovim**（本環境のエディタ）：[dotfyle.com](https://dotfyle.com/)。コミュニティが運営し、実際のユーザー設定から1000以上のプラグインを毎日索引化して、実際の使用状況に基づいて順位付けしている。Neovimにとって真に独立した（GitHubホスティングに依存しない発見手段の）唯一の層である。`awesome-neovim`はGitHub上のキュレーションリストであり、独立したレジストリではない。［コミュニティ］
- **VSCodium系**：[Open VSX Registry](https://open-vsx.org/)。Eclipse Foundationが運営し、MicrosoftのMarketplace利用規約から独立している。本ユーザーはVS CodeではなくNeovimを使用しているため直接の関係はないが、網羅性のために記載する。［公式］
- **Zsh**：GitHub以外の専用レジストリは見つからなかった。oh-my-zshのプラグイン一覧、zinit、awesome-zsh-pluginsはいずれもGitHub上のキュレーションである。［コミュニティ、GitHubのみ］
- **espanso**：[Espanso Hub](https://hub.espanso.org/)は独自の検索UIを持つが、基盤となるパッケージリポジトリは`github.com/espanso/hub`であり、UI層にすぎず、独立したホスティング基盤ではない。［コミュニティ、GitHubベース］
- **fcitx5**：テーマや辞書はGitHubで配布されており（例：`catppuccin/fcitx5`）、専用レジストリは見つからなかった。
- **Hyprland/Waybar**：[ML4W](https://ml4w.com/)は独自サイトを持つが、基盤となるdotfilesリポジトリはGitHub上にある。Codeberg上のHyprland dotfilesの例（`codeberg.org/hidayry/hyprland-dotfiles`）が見つかり、GitHub以外のホスティングが個別には存在することを示しているが、専用のギャラリー／マーケットプレイスサイトは見つからなかった。
- **今回の結論**：dotfyle.com（Neovim）は、本スタックに実際に関係するGitHub以外の発見手段として際立っている。Zsh/fcitx5/Hyprland/Waybarは、依然として事実上GitHubのみである。

## 対応の候補

- [ ] 本リポジトリで設定しているMCPサーバー（`.mcp.json`／設定）をClaude Connectors DirectoryおよびDocker MCP Catalogと照合し、重複や不足を確認する。未実施。
- [ ] AURの`claude-code`パッケージを自動更新のために追跡する価値があるか、あるいは本マシンではネイティブインストーラーを正とすべきかを確認する。未決定。
- [ ] 本記録に基づくインストール、設定変更、MCPの追加は一切行っていない。上記の項目はすべて提案にすぎない。

## スキャン記録

| 日付 | 対象カテゴリ | 備考 |
| --- | --- | --- |
| 2026-09-30 | モデル、ハーネス、MCPとコネクタ、拡張機能 | 初期スキャン。本セッションで既に行った調査に基づく、本記録の最初の記載。 |
