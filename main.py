import argparse
from datetime import datetime, timedelta
import requests
import shlex
import sys

parser = argparse.ArgumentParser(
    prog='trending-repos',
    description='GitHub のトレンドリポジトリを取得します'
)
parser.add_argument('--duration', '-d',
                    choices=['day', 'week', 'month','year'],
                    default='week',
                    help='期間を指定 (day, week, month)')
parser.add_argument('--limit', '-l',
                    type=int,
                    default=10,
                    help='表示件数 (デフォルト: 10)')

# 入力を受け取る
user_input = input().strip()
tokens = shlex.split(user_input)

# コマンド名を確認
if not tokens or tokens[0] != 'trending-repos':
    print("Error: 'trending-repos' コマンドを入力してください")
    sys.exit(1)

# コマンド名以降の引数を argparse に渡す
args = parser.parse_args(tokens[1:])

# API問い合わせ
duration_days = {'day': 1, 'week': 7, 'month': 30,'year': 365}
since = datetime.now() - timedelta(days=duration_days[args.duration])
date_str = since.strftime('%Y-%m-%d')

url = f"https://api.github.com/search/repositories?q=created:>{date_str}&sort=stars&order=desc&per_page={args.limit}"

try:
    res = requests.get(url, timeout=10)
    res.raise_for_status()
except requests.exceptions.Timeout:
    print("Error: リクエストがタイムアウトしました")
    sys.exit(1)
except requests.exceptions.HTTPError:
    print(f"Error: HTTPエラー ({res.status_code})")
    sys.exit(1)
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
    sys.exit(1)

data = res.json()

# 結果を表示
print(f"\n🔥 過去 {args.duration} のトレンドリポジトリ（上位 {args.limit}件）\n")
for i, repo in enumerate(data['items'], 1):
    print(f"{i}. {repo['full_name']} ⭐ {repo['stargazers_count']}")
    if repo['description']:
        print(f"   {repo['description'][:100]}...")
    print(f"   🔗 {repo['html_url']}\n")