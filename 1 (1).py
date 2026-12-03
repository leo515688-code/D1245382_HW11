# ==========================================
# 作業編號：HW11
# 題目：第 1 題｜廣告素材真的值得加碼嗎？
# 姓名：連廣晉
# 學號：D1245382
# ==========================================

# ------------------------------------------
# 共用學號輸入設定
# ------------------------------------------
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)

# ------------------------------------------
# 第一題原始資料設定
# ------------------------------------------
N = 100 + S
CPA_LIMIT = 80 + S
CTR_MIN = 0.02

ads = [
    {"id": f"{student_id}-A", "impressions": 0,       "clicks": 0,           "spend": 0,                         "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100 * N, "clicks": 2 * N,       "spend": CPA_LIMIT,                 "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100 * N, "clicks": 2 * N,       "spend": 2 * CPA_LIMIT,             "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100 * N, "clicks": N * (1 + S % 2), "spend": CPA_LIMIT,               "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100 * N, "clicks": 3 * N,       "spend": 2 * CPA_LIMIT + 2 * (S % 3 - 1), "orders": 2},
]

# ------------------------------------------
# 測試一：CTR_MIN = 0.02
# ------------------------------------------
CTR_MIN = 0.02
print("=" * 55)
print("學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    # 1. 優先判斷曝光是否為 0，避免除以零錯誤
    if ad["impressions"] == 0:
        ctr = None
        cpa = None if ad["orders"] == 0 else ad["spend"] / ad["orders"]
        decision = "尚無曝光"
    else:
        # 計算 CTR 與 CPA（有訂單才計算 CPA，無訂單為 None）
        ctr = ad["clicks"] / ad["impressions"]
        cpa = ad["spend"] / ad["orders"] if ad["orders"] > 0 else None

        # 2. CTR 達 CTR_MIN，且有訂單 (短路 and) CPA 不高於 CPA_LIMIT
        if ctr >= CTR_MIN and (ad["orders"] > 0 and cpa <= CPA_LIMIT):
            decision = "加碼"
        # 3. 其餘 CTR 達 CTR_MIN 者
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        # 4. 其餘
        else:
            decision = "換素材"

    print(f"代碼: {ad['id']} | CTR: {ctr} | CPA: {cpa} | 決策: {decision}")

# ------------------------------------------
# 測試二：只調整 CTR_MIN = 0.025
# ------------------------------------------
CTR_MIN = 0.025
print("=" * 55)
print("學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)

for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None if ad["orders"] == 0 else ad["spend"] / ad["orders"]
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        cpa = ad["spend"] / ad["orders"] if ad["orders"] > 0 else None

        if ctr >= CTR_MIN and (ad["orders"] > 0 and cpa <= CPA_LIMIT):
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

    print(f"代碼: {ad['id']} | CTR: {ctr} | CPA: {cpa} | 決策: {decision}")