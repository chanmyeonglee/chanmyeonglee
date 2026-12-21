## Hi👋

<!--
**chanmyeonglee/chanmyeonglee** is a ✨ _special_ ✨ repository because its `README.md` (this file) appears on your GitHub profile.

Here are some ideas to get you started:

- 🔭 I’m currently working on ...
- 🌱 I’m currently learning ...
- 👯 I’m looking to collaborate on ...
- 🤔 I’m looking for help with ...
- 💬 Ask me about ...
- 📫 How to reach me: ...
- 😄 Pronouns: ...
- ⚡ Fun fact: ...
-->

h = "https" + "://"
s = "img.shields" + ".io/badge/"
m = "mazassumnida" + ".wtf/api/v2/generate_badge?boj=chanmyeonglee"
u = "solved" + ".ac/chanmyeonglee"

readme_content = f"""### 🛠 Tech Stack
![Python]({h}{s}Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![C++]({h}{s}C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![Java]({h}{s}Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Git]({h}{s}Git-F05032?style=for-the-badge&logo=git&logoColor=white)

### 🏆 Algorithm Tier
[![Solved.ac Profile]({h}{m})]({h}{u})

### 📈 Cumulative Contributions
![Cumulative Commits](./cumulative_commits.png)
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme_content)
