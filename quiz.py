import random

from data_loader import HistoricalEvent


def normalize(s: str) -> str:
    return s.strip().replace("年", "").replace(" ", "").replace("\u3000", "")


def check_year_answer(user_input: str, correct_time: str) -> bool:
    user = normalize(user_input)
    correct = normalize(correct_time)
    return user == correct or (len(user) > 0 and (user in correct or correct in user))


def check_event_answer(user_input: str, events: list[str]) -> bool:
    user = user_input.strip()
    if not user:
        return False
    for event in events:
        if user in event or event in user:
            return True
    return False


class Quiz:
    def __init__(self, data: list[HistoricalEvent]):
        self.data = data

    def _build_pools(self):
        event_pairs = []
        for entry in self.data:
            for e in entry.events:
                event_pairs.append((entry.time, e))
        time_entries = [(e.time, e.events) for e in self.data]
        return event_pairs, time_entries

    def run(self, num_questions: int = 10):
        event_pairs, time_entries = self._build_pools()
        random.shuffle(event_pairs)
        random.shuffle(time_entries)

        questions = []
        ei, ti = 0, 0
        for _ in range(num_questions):
            if random.choice([True, False]) and ei < len(event_pairs):
                t, ev = event_pairs[ei]
                ei += 1
                questions.append({"type": "event_to_year", "time": t, "event": ev})
            elif ti < len(time_entries):
                t, evs = time_entries[ti]
                ti += 1
                questions.append({"type": "year_to_event", "time": t, "events": evs})
            elif ei < len(event_pairs):
                t, ev = event_pairs[ei]
                ei += 1
                questions.append({"type": "event_to_year", "time": t, "event": ev})
            else:
                break

        score = 0
        results = []

        for i, q in enumerate(questions, 1):
            print(f"\n--- 第 {i}/{len(questions)} 题 ---")
            if q["type"] == "event_to_year":
                print(f"「{q['event']}」发生在哪一年？")
                answer = input("你的答案: ").strip()
                correct = check_year_answer(answer, q["time"])
                if correct:
                    print("✓ 正确！")
                    score += 1
                else:
                    print(f"✗ 错误！正确答案: {q['time']}")
            else:
                print(f"「{q['time']}」发生了哪件大事？")
                answer = input("你的答案: ").strip()
                correct = check_event_answer(answer, q["events"])
                if correct:
                    print("✓ 正确！")
                    score += 1
                else:
                    print(f"✗ 错误！正确答案之一: {q['events'][0]}")

            results.append({
                "type": q["type"],
                "time": q["time"],
                "event": q.get("event", ""),
                "events": q.get("events", []),
                "user_answer": answer,
                "correct": correct,
            })

        self._show_summary(score, len(questions), results)

    def _show_summary(self, score: int, total: int, results: list[dict]):
        print(f"\n{'='*40}")
        print("答题结束！")
        print(f"正确: {score}/{total}")
        print(f"正确率: {score/total*100:.1f}%")
        print(f"{'='*40}")

        wrong = [r for r in results if not r["correct"]]
        if wrong:
            print("\n错题回顾:")
            for r in wrong:
                if r["type"] == "event_to_year":
                    print(f"  ✗ 「{r['event']}」→ {r['time']}  (你的答案: {r['user_answer']})")
                else:
                    events_str = "、".join(r["events"])
                    print(f"  ✗ {r['time']} → {events_str}  (你的答案: {r['user_answer']})")
