import os
import requests
import matplotlib.pyplot as plt
from datetime import datetime

TOKEN = os.environ["GH_TOKEN"]
USERNAME = "chanmyeonglee"

query = """
query($userName:String!) {
  user(login: $userName){
    contributionsCollection {
      contributionCalendar {
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""

headers = {"Authorization": f"Bearer {TOKEN}"}
api_url = "".join(["https://", "api.", "github", ".com/", "graphql"])
response = requests.post(
    api_url,
    json={"query": query, "variables": {"userName": USERNAME}},
    headers=headers,
)
data = response.json()


weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
dates = []
cumulative_counts = []
total = 0

for week in weeks:
    for day in week["contributionDays"]:
        count = day["contributionCount"]
        date_str = day["date"]
        # 커밋이 시작된 이후(또는 2026년 12월 이후) 데이터부터 깔끔하게 표시하려면 조건 조절 가능
        if date_str >= "2026-12-01":
            total += count
            dates.append(datetime.strptime(date_str, "%Y-%m-%d").strftime("%m/%d"))
            cumulative_counts.append(total)

# 다크 모드/라이트 모드 어디서나 잘 보이는 GitHub 초록색 테마 디자인
plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(10, 4), dpi=150)
fig.patch.set_facecolor("#0d1117")
ax.set_facecolor("#0d1117")

ax.plot(dates, cumulative_counts, color="#39d353", linewidth=2.5, marker="o", markersize=4)
ax.fill_between(dates, cumulative_counts, color="#39d353", alpha=0.15)

# 마지막 지점에 현재 총 누적 수 표시
if cumulative_counts:
    ax.annotate(
        f"{cumulative_counts[-1]} commits",
        xy=(len(dates) - 1, cumulative_counts[-1]),
        xytext=(-10, 10),
        textcoords="offset points",
        color="#39d353",
        fontweight="bold",
        fontsize=10,
    )

ax.set_title(f"{USERNAME}'s Cumulative Contributions", color="#c9d1d9", fontsize=13, fontweight="bold", pad=15)
ax.grid(True, linestyle="--", alpha=0.2, color="#8b949e")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#30363d")
ax.spines["bottom"].set_color("#30363d")
ax.tick_params(colors="#8b949e", labelsize=8)

# X축 날짜가 너무 겹치지 않게 간격 조절
step = max(1, len(dates) // 10)
ax.set_xticks(range(0, len(dates), step))
ax.set_xticklabels([dates[i] for i in range(0, len(dates), step)])

plt.tight_layout()
plt.savefig("cumulative_commits.png")
