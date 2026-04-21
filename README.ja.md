[English](README.md) | **日本語**

<p align="center"><img src="https://raw.githubusercontent.com/izag8216/meetux/main/assets/banner.svg" alt="meetux" width="820"></p>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/Tests-90%20passed-brightgreen?style=for-the-badge)](tests/)
[![Coverage](https://img.shields.io/badge/Coverage-95%25-green?style=for-the-badge)](tests/)
[![License](https://img.shields.io/badge/License-MIT-2E8B57?style=for-the-badge)](LICENSE)

**meetux** は会議ノートテンプレートを瞬時に生成するCLIツール。スタンドアップ、1on1、スプリントレビュー、ブレインストーム、面接の5種類のプリセットを搭載。日付・ファイル名を自動生成、設定不要ですぐ使えます。

## 特徴

- **5種類のテンプレート** -- standup、1-on-1、sprint-review、brainstorm、interview
- **スマートエイリアス** -- `1on1`、`sprint`、`brain`、`stand-up` 全て対応
- **日付・時刻自動挿入** -- ヘッダーの手動入力不要
- **一貫したファイル名** -- `{date}_{template}_{slug}.md` 命名規則
- **カスタム変数** -- `--var key=value` でテンプレート固有フィールドを指定
- **stdout出力対応** -- ファイルまたはパイプ出力を選択可能
- **依存ライブラリ不要** -- Python標準ライブラリのみ

## インストール

```bash
pip install meetux
```

ソースから:

```bash
git clone https://github.com/izag8216/meetux.git
cd meetux
pip install -e .
```

## クイックスタート

```bash
# スタンドアップノートを生成
meetux generate standup --topic "Sprint 12"

# 日付と参加者を指定して1on1ノート
meetux generate 1on1 --with "Alice" --date 2026-04-18

# テンプレートをプレビュー（ファイル作成なし）
meetux show brainstorm --topic "機能アイデア"

# 利用可能テンプレート一覧
meetux list

# ファイル名だけ確認
meetux filename standup --topic "Daily"

# カスタム変数
meetux generate standup --var team=Backend --var sprint=42
```

## コマンド

| コマンド | エイリアス | 説明 |
|---------|-----------|------|
| `generate <template>` | `gen`, `g` | テンプレートから会議ノートを生成 |
| `list` | `ls` | 利用可能テンプレート一覧 |
| `show <template>` | `s` | テンプレートをstdoutにプレビュー |
| `filename <template>` | `fn` | 生成されるファイル名を表示 |

## テンプレート

| テンプレート | エイリアス | 説明 |
|------------|-----------|------|
| `standup` | `stand-up` | デイリースタンドアップ（昨日/今日/ブロッカー） |
| `one-on-one` | `1on1`, `1-on-1` | マネージャーとの1on1（フィードバックセクション付き） |
| `sprint-review` | `sprint`, `review` | スプリントレビュー＋レトロスペクティブ |
| `brainstorm` | `brain` | アイデア出しセッション（スコアリングマトリックス付き） |
| `interview` | -- | 面接評価（評価基準付き） |

## オプション

| オプション | 短縮 | 説明 |
|-----------|------|------|
| `--topic` | `-t` | 会議のトピック/タイトル |
| `--with` | | 参加者名 |
| `--date` | `-d` | 会議日付（YYYY-MM-DD） |
| `--output` | `-o` | 出力ファイルパス |
| `--stdout` | | ファイルではなくstdoutに出力 |
| `--var` | | カスタム変数（key=value、繰り返し指定可） |

## 使用例

```bash
# 今日のスタンドアップ
meetux g standup -t "Sprint 12"

# 日付・参加者指定の1on1
meetux g 1on1 --with "Alice" -d 2026-04-18

# ブレインストームをstdoutへ（パイプ対応）
meetux show brainstorm -t "新機能" | tee notes.md

# 面接ノート
meetux g interview -t "シニアエンジニア" --with "Bob"

# 出力先指定のスプリントレビュー
meetux g sprint-review -t "Sprint 12" -o reviews/sprint12.md

# テンプレート一覧（JSON形式）
meetux list --json
```

## ライセンス

MIT License -- 詳細は [LICENSE](LICENSE) を参照してください。
