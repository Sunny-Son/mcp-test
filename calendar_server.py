from mcp.server.fastmcp import FastMCP

mcp = FastMCP("calendar")

# 가상 데이터 (키: "tomorrow" 또는 YYYY-MM-DD)
EVENTS = {
    "tomorrow": [
        {"time": "09:00-10:00", "title": "주간 팀 미팅"},
        {"time": "14:00-15:30", "title": "고객사 데모 리허설"},
    ],
    "2026-12-04": [
        {"time": "11:00-12:00", "title": "분기 리뷰"},
    ],
}


@mcp.tool()
def list_events(date: str = "tomorrow") -> list:
    """특정 날짜의 캘린더 일정을 조회합니다. 일정 확인, 시간 충돌 점검이 필요할 때 사용하세요."""
    return EVENTS.get(date, [])


if __name__ == "__main__":
    mcp.run()
