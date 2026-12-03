# HW11 第三題：髒資料裡的折扣碼轉換率能直接平均嗎？
# 檔案名稱：q3_coupon_report.py

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

records = [
    {"id": f"{student_id}-R1", "visits": 20 + S, "raw_orders": "3"},
    {"id": f"{student_id}-R2", "visits": 20 + S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 10 + (S % 20), "raw_orders": "abc"},
    {"id": f"{student_id}-R4", "visits": 15 + (S % 15), "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 25 + (S % 10), "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2, "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 30 + (S % 25), "raw_orders": "4"},
    {"id": f"{student_id}-R8", "visits": 18 + (S % 12), "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 0, "raw_orders": "0"},
]

# 測試一：R6 visits = 2
print("學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw = record["raw_orders"]

    if raw is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rid, "狀態:", status)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rid, "狀態:", status)
        else:
            if 0 <= orders <= visits:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                rate = orders / visits if visits > 0 else None
                print(rid, "狀態:", status, "兌換次數:", orders, "單筆轉換率:", rate)
            else:
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rid, "狀態:", status)

overall_rate = total_orders / total_visits if total_visits > 0 else None
print("四類筆數:", counts)
print("有效總人次:", total_visits, "有效總兌換:", total_orders, "加總轉換率:", overall_rate)

# 測試二：將 records[5]["visits"] 改為 3
records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw = record["raw_orders"]

    if raw is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rid, "狀態:", status)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rid, "狀態:", status)
        else:
            if 0 <= orders <= visits:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                rate = orders / visits if visits > 0 else None
                print(rid, "狀態:", status, "兌換次數:", orders, "單筆轉換率:", rate)
            else:
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rid, "狀態:", status)

overall_rate = total_orders / total_visits if total_visits > 0 else None
print("四類筆數:", counts)
print("有效總人次:", total_visits, "有效總兌換:", total_orders, "加總轉換率:", overall_rate)
