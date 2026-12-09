from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

# 가상 데이터
FORECAST = {
    "서울": {"sky": "맑음", "low": 3, "high": 11, "rain_pct": 10},
    "부산": {"sky": "비", "low": 8, "high": 14, "rain_pct": 80},
    "제주": {"sky": "흐림", "low": 9, "high": 15, "rain_pct": 40},
}


@mcp.tool()
def get_forecast(city: str, date: str = "tomorrow") -> dict:
    """도시의 날씨 예보를 조회합니다. 날씨, 기온, 강수확률, 우산/복장 판단이 필요할 때 사용하세요."""
    data = FORECAST.get(city)
    if not data:
        return {"error": f"'{city}' 예보 데이터가 없습니다. 지원 도시: {', '.join(FORECAST)}"}
    return {"city": city, "date": date, **data}


if __name__ == "__main__":
    mcp.run() 
