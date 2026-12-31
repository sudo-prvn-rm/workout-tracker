import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / 'workout_plan.json') as f:
    plan = json.load(f)

lines = []
lines.append("# 🏋️ 59-Day Gym & Aesthetic Transformation Curriculum")
lines.append("**Dates**: January 1, 2027 – February 28, 2027 (2 Months / 59 Days)")
lines.append("**Schedule**: Morning-Only Gym Session (~60–70 min) · Wednesday Rest (Normal Weeks) · Sunday Rest (Every 3rd Week — Home Town)")
lines.append("**Diet**: 4 Eggs (2 AM / 2 PM), 2 Bananas, Moong Sprouts + 5 Almonds, 1 Scoop Protein Powder, 1 Omega-3 Fish Oil + PG Meals\n")
lines.append("---\n")

curr_phase = 0
for day in plan:
    if day['phase'] != curr_phase:
        curr_phase = day['phase']
        lines.append(f"\n## 🏆 {day['phaseName']}")
        lines.append(f"_{day['tempoNote']}_\n")

    hw_tag = " · 🏠 Home Town Week (Sunday Rest)" if day.get('isHometownWeek') else ""
    lines.append(f"### Day {day['day']} · {day['weekday']}, {day['date']} — {day['title']}")
    lines.append(f"- **Split**: {day['bodyPart']} · **Week**: {day['week']} · **Phase**: {day['phase']}{hw_tag}")

    lines.append("\n#### ☀️ Morning Gym Session")
    for ex in day['morning']:
        yt_link = f"[{ex['ytLabel']}]({ex['yt']})" if ex.get('yt') else ""
        if ex.get("kind") == "warmup":
            lines.append(f"- [ ] **{ex['name']}** · {ex['duration']} with {ex['coach']} · {yt_link}")
            continue
        lines.append(f"- [ ] **{ex['name']}** (`{ex['eqLabel']}`): {ex['sets']} sets × {ex['reps']} | **Load**: {ex['load']} | **Tempo**: {ex['tempo']} | **Rest**: {ex['rest']} {yt_link}")
        if ex.get('fallback'):
            lines.append(f"  - *Fallback*: {ex['fallback']}")

    n = day['nutrition']
    lines.append("\n#### 🥗 Daily Nutrition & Supplement Protocol")
    lines.append(f"> **Checklist**: {n['highlight']}")
    lines.append(f"- **Breakfast**: {n['breakfast']}")
    lines.append(f"- **Lunch**: {n['lunch']}")
    lines.append(f"- **Snack**: {n['snack']}")
    lines.append(f"- **Dinner**: {n['dinner']}")
    lines.append(f"- **Target Protein**: {n['estProtein']}\n")
    lines.append("---\n")

with open(BASE_DIR / 'curriculum.md', 'w') as f:
    f.write("\n".join(lines))

print("Generated curriculum.md successfully!")
