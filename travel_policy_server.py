from mcp.server.fastmcp import FastMCP

mcp = FastMCP("travel-policy")

# 가상 규정 (도시별 1박 숙박 한도 / 일 식비 / 교통비, 단위: 원)
RATES = {
    "서울": {"hotel": 150000, "meal": 40000, "transport": 30000},
    "부산": {"hotel": 130000, "meal": 35000, "transport": 60000},
    "제주": {"hotel": 140000, "meal": 35000, "transport": 80000},
}

POLICY_TEXT = """# 출장비 규정 (데모용 가상 문서)
1. 숙박비: 서울 15만원, 부산 13만원, 제주 14만원 (1박 기준 한도)
2. 식비: 일 3.5만~4만원
3. 교통비: 편도 실비 정산, 도시별 일 평균 기준 적용
4. 영수증은 출장 종료 후 3영업일 이내 제출
5. 2박 이상 출장은 팀장 사전 승인 필요
"""


# Tool: 모델이 필요할 때 호출
@mcp.tool()
def estimate_expense(city: str, nights: int = 1) -> dict:
    """출장 예상 경비를 계산합니다. 출장비, 숙박비, 경비 견적이 필요할 때 사용하세요."""
    r = RATES.get(city)
    if not r:
        return {"error": f"'{city}' 규정 데이터가 없습니다. 지원 도시: {', '.join(RATES)}"}
    days = nights + 1
    total = r["hotel"] * nights + (r["meal"] + r["transport"]) * days
    return {
        "city": city,
        "nights": nights,
        "hotel": r["hotel"] * nights,
        "meals": r["meal"] * days,
        "transport": r["transport"] * days,
        "total": total,
        "currency": "KRW",
    }


# Resource: 사용자/앱이 첨부하는 읽기 전용 문서
@mcp.resource("policy://travel")
def travel_policy() -> str:
    """사내 출장비 규정 문서"""
    return POLICY_TEXT


# Prompt: 사용자가 선택하는 재사용 템플릿
@mcp.prompt()
def trip_checklist(city: str) -> str:
    """출장 준비 체크리스트 템플릿"""
    return (
        f"{city} 출장 준비 체크리스트를 작성해 주세요. "
        "내일 일정, 날씨, 예상 경비, 출장비 규정을 확인할 수 있는 도구/자료를 활용하고, "
        "(1) 일정 (2) 복장·준비물 (3) 예상 경비 (4) 정산 유의사항 순서로 정리해 주세요."
    )


if __name__ == "__main__":
    mcp.run()
