import random

def generate_study_plan(subjects, hours_per_day, exam_date):
    plan = f"study plan until {exam_date}:\n\n"

    # list of tips
    tips = [
        "focus on key concepts and practice problems",
        "review previous mistakes to avoid repeating them",
        "use flashcards for quick memory boosts",
        "teach the topic to someone else to reinforce learning",
        "take a short walk between study sessions to refresh your mind",
        "summarize each topic in your own words",
        "try solving past exam questions",
        "use diagrams and visuals to understand complex ideas",
        "highlight the most important points in your notes",
        "set mini-goals and reward yourself for completing them"
    ]

    # generate few days of plan
    days = min(7, len(subjects)*2)  # 1 week max
    for day in range(1, days+1):
        plan += f"day {day}:\n"
        # random subjects
        daily_subjects = random.sample(subjects, k=min(len(subjects), 2))
        for subj in daily_subjects:
            # random tip / subject
            tip = random.choice(tips)
            plan += f"  ▸ study {subj} for {hours_per_day//len(daily_subjects)} hours\n"
            plan += f"    ★ Tip: {tip}\n"
        plan += "\n"

    plan += "remember to take breaks and review difficult topics (•̀ᴗ•́ )و\n"
    plan += "good luck with your exams!"
    return plan
