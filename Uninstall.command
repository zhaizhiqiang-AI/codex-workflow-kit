#!/bin/sh
cd "$(dirname "$0")" || exit 1
status=1
if command -v python3 >/dev/null && python3 -c 'import sys,sqlite3;sys.exit(sys.version_info < (3,9))'; then
    python3 -I manage.py uninstall
    status=$?
else
    echo "需要 Python 3.9 或更高版本（含 sqlite3）。安装后再双击本文件。"
    echo "https://www.python.org/downloads/"
fi
if [ -t 0 ]; then
    printf '\n按回车键关闭窗口…'
    read -r unused
fi
exit "$status"
