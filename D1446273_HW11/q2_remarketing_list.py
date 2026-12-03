# HW11 第二題：再行銷名單要在預算與人數上限內停下來
# 檔案名稱：q2_remarketing_list.py

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 25, "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1, "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - (BUDGET // 2), "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0, "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1, "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0, "unsubscribed": False},
]

# 測試一：MAX_SENDS = 3
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    pid = person["id"]
    cost = person["cost"]
    unsub = person["unsubscribed"]
    checked += 1
    i += 1

    if pid in sent_ids:
        status = "重複"
        print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if unsub:
        status = "已退訂"
        print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if cost > remaining:
        status = "預算不足"
        print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue

    remaining -= cost
    sent_ids.append(pid)
    status = "已發送"
    print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID清單:", sent_ids)
print("總花費:", total_spent, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", unchecked)

# 測試二：MAX_SENDS = 4
MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    pid = person["id"]
    cost = person["cost"]
    unsub = person["unsubscribed"]
    checked += 1
    i += 1

    if pid in sent_ids:
        status = "重複"
        print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if unsub:
        status = "已退訂"
        print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue
    if cost > remaining:
        status = "預算不足"
        print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        continue

    remaining -= cost
    sent_ids.append(pid)
    status = "已發送"
    print(pid, "狀態:", status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID清單:", sent_ids)
print("總花費:", total_spent, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", unchecked)
