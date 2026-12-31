import argparse
import os
import re
import sqlite3
from pathlib import Path

def key(value):
    if not re.fullmatch(r'[a-z][a-z0-9_-]{0,47}', value):
        raise argparse.ArgumentTypeError('请使用小写英文键名')
    return value

def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest='action', required=True)
    commands.add_parser('list')
    for action in ('get', 'set', 'forget'):
        sub = commands.add_parser(action)
        sub.add_argument('topic', type=key)
        if action != 'get':
            sub.add_argument('name', type=key)
        if action == 'set':
            sub.add_argument('value')
    args = parser.parse_args()
    os.umask(0o077)
    db = Path.home() / '.codex/personal-workflow/preferences.sqlite3'
    if args.action == 'set':
        value = args.value.strip()
        if not value or len(value) > 240 or not value.isprintable():
            parser.error('偏好应为 1 到 240 个可打印字符')
        db.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    elif not db.exists():
        print('暂无记录')
        return
    with sqlite3.connect(db) as conn:
        if args.action == 'set':
            conn.execute('CREATE TABLE IF NOT EXISTS prefs(topic TEXT, name TEXT, value TEXT, PRIMARY KEY(topic,name))')
            conn.execute('INSERT OR REPLACE INTO prefs VALUES(?,?,?)', (args.topic,args.name,value))
        elif args.action == 'forget':
            conn.execute('PRAGMA secure_delete=ON')
            result = conn.execute('DELETE FROM prefs WHERE topic=? AND name=?',(args.topic,args.name))
            print('已删除' if result.rowcount else '未找到')
        if args.action == 'list':
            rows = conn.execute('SELECT * FROM prefs ORDER BY topic,name')
        else:
            rows = conn.execute('SELECT * FROM prefs WHERE topic=? ORDER BY name',(args.topic,))
        print('\n'.join(f'{t}.{k} = {v}' for t,k,v in rows) or '暂无记录')

if __name__ == '__main__':
    main()
