#!/usr/bin/env bash
# 가상환경(.venv)만 만들고 전역 설정/시스템 파이썬은 건드리지 않습니다.
set -euo pipefail
cd "$(dirname "$0")"
python3 -m venv .venv
.venv/bin/pip install -q "mcp[cli]<2"
cat > .mcp.json <<'JSON'
{
  "mcpServers": {
    "weather":       { "command": ".venv/bin/python", "args": ["weather_server.py"] },
    "calendar":      { "command": ".venv/bin/python", "args": ["calendar_server.py"] },
    "travel-policy": { "command": ".venv/bin/python", "args": ["travel_policy_server.py"] }
  }
}
JSON
echo "완료. 이 폴더에서 'claude' 를 실행한 뒤 /mcp 로 서버 3개를 확인하세요."
