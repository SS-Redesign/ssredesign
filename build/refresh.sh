#!/bin/sh
# Daily refresh. Run from anywhere. Needs /tmp/cal.txt and /tmp/fx.txt (fetched calendar and fixture pages, as markdown text).
set -e
cd "$(dirname "$0")/.."
[ -s /tmp/cal.txt ] && [ -s /tmp/fx.txt ] && python3 build/refresh_calendar.py /tmp/cal.txt /tmp/fx.txt || echo "calendar not refreshed"
python3 build/refresh_news.py assets/news || echo "news not refreshed"
python3 build/build.py
