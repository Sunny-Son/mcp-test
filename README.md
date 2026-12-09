# MCP 데모: 출장 준비 도우미

가상 데이터 기반 MCP 서버 3개. Claude가 목적에 맞는 서버를 골라 호출하는 모습을 보여줍니다.

## Claude Code로 실행 (전역 설정 변경 없음, 권장)

```
cd mcp-demo
bash setup.sh      # .venv 생성 + mcp<2 설치 + .mcp.json 생성
claude             # 이 폴더에서 실행
```

1. 처음에 프로젝트 MCP 서버 승인 프롬프트가 뜨면 승인합니다.
2. `/mcp`로 weather, calendar, travel-policy 3개가 connected인지 확인합니다.
3. 아래 "시연 순서"를 그대로 입력합니다. Resource는 `@` 입력으로 `policy://travel`을 선택해 첨부하고, Prompt는 `/mcp__travel-policy__trip_checklist 부산` 형태로 실행합니다.

서버 등록은 `.mcp.json`(이 폴더 전용)이 담당하므로 `claude_desktop_config.json`은 필요 없습니다.

---

## (참고) Claude 데스크톱 전역 설정으로 실행

```
pip3 install "mcp[cli]<2"
```

주의: mcp 2.x에서는 `FastMCP`가 `MCPServer`로 이름이 바뀌어 이 코드가 동작하지 않습니다. 반드시 `<2`로 고정하세요.

`claude_desktop_config.json`의 `/절대경로`를 실제 폴더 경로로 바꾼 뒤,
Claude 설정(Settings → Developer → Edit Config)의 `mcpServers`에 병합하고 앱을 완전히 재시작합니다.
(`python3` 실행이 안 되면 `which python3` 결과의 전체 경로를 `command`에 넣으세요.)

## 원본 JSON 보기 (선택)

```
npx @modelcontextprotocol/inspector python3 travel_policy_server.py
```

Tools / Resources / Prompts 탭에서 `tools/list`, `resources/list`, `prompts/list` 원본을 확인합니다.

## 시연 순서

| 단계 | 입력 | 기대 결과 |
|---|---|---|
| 1. 단일 서버 | "내일 부산 날씨 알려줘" | `weather`만 호출 |
| 2. 복수 서버 | "내일 부산 출장 가는데 준비할 것 정리해줘" | `calendar` + `weather` + `travel-policy` 호출 후 종합 |
| 3. Resource | `+` 메뉴에서 `policy://travel` 첨부 → "숙박비 한도 얼마야?" | 첨부 문서를 근거로 답변 |
| 4. Prompt | `+` 메뉴에서 `trip_checklist` 선택 (city=부산) | 템플릿 기반 체크리스트 |

## 멘트

"서버를 지정하지 않았습니다. 각 Tool의 description만 보고 Claude가 목적에 맞는 서버를 스스로 선택했습니다."

## 대비 시연

`weather` 서버를 끄고 2단계를 다시 실행하면, 날씨는 확인 불가로 답하고 나머지만 종합합니다.

## 참고

- 모든 데이터는 가상입니다. 지원 도시: 서울, 부산, 제주.
- 명시한 날짜는 `tomorrow` 또는 `2026-12-04`만 일정 데이터가 있습니다.
# mcp-test
