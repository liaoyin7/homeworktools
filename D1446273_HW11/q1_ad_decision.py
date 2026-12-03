# HW11 第一題：廣告素材真的值得加碼嗎？
# 檔案名稱：q1_ad_decision.py

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

N = 100 + S
CPA_LIMIT = 80 + S
CTR_MIN = 0.02

ads = [
    {"id": f"{student_id}-A", "impressions": 0, "clicks": 0, "spend": 0, "orders": 0},
    {"id": f"{student_id}-B", "impressions": N * 100, "clicks": N * 2, "spend": 600 + S, "orders": 0},
    {"id": f"{student_id}-C", "impressions": N * 100, "clicks": N * 2, "spend": 2 * CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-D", "impressions": N * 100, "clicks": N * 2, "spend": CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-E", "impressions": N * 100, "clicks": N * 3, "spend": CPA_LIMIT - 1, "orders": 1},
]

# 測試一：CTR_MIN = 0.02
print("學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] > 0:
            cpa = ad["spend"] / ad["orders"]
        else:
            cpa = None

        if ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)

# 測試二：CTR_MIN = 0.025
CTR_MIN = 0.025
print("學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] > 0:
            cpa = ad["spend"] / ad["orders"]
        else:
            cpa = None

        if ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)
