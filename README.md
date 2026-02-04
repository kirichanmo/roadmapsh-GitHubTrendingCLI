# GitHub Trending CLI

GitHub のトレンドリポジトリをコマンドラインから取得するツール。

[roadmap.sh](https://roadmap.sh) のプロジェクト課題です。

https://roadmap.sh/projects/github-trending-cli

## 必要要件

- Python 3.x
- requests

```bash
pip install requests
```

## 使い方

```bash
python main.py
```

実行後、コマンドを入力：

```
trending-repos [オプション]
```

### オプション

| オプション | 短縮形 | 説明 | デフォルト |
|-----------|--------|------|-----------|
| `--duration` | `-d` | 期間 (day, week, month, year) | week |
| `--limit` | `-l` | 表示件数 | 10 |
| `--help` | `-h` | ヘルプを表示 | - |

### 例

```bash
# 過去1週間のトレンド（デフォルト）
trending-repos

# 過去1ヶ月のトレンド上位20件
trending-repos --duration month --limit 20

# 短縮形
trending-repos -d year -l 5
```

## 出力例

```
🔥 過去 week のトレンドリポジトリ（上位 5件）

1. owner/repo ⭐ 1500
   This is a description of the repository...
   🔗 https://github.com/owner/repo

2. owner/repo2 ⭐ 1200
   Another repository description...
   🔗 https://github.com/owner/repo2
```

## API

GitHub Search API を使用しています。認証なしの場合、レート制限があります（10リクエスト/分）。
