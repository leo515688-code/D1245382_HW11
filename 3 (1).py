# ==========================================
# 作業編號：HW11
# 題目：第 3 題｜折扣碼轉換報表：零、缺漏、錯誤可以混在一起嗎？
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
# 第三題原始資料設定
# ------------------------------------------
records = [
    {"id": f"{student_id}-R1", "visits": 40 + S, "raw_orders": str(4 + S % 3)},
    {"id": f"{student_id}-R2", "visits": 20 + S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30 + S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10 + S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10 + S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,      "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,      "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10 + S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10 + S, "raw_orders": str(2 + S % 2)},
]

# ------------------------------------------
# 測試一：R6 的 visits = 2
# ------------------------------------------
print("=" * 65)
print("學號", student_id, "測試一", "R6設定", records[5])

# 每次重跑都從零統計
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    # 1. raw_orders is None：缺漏
    if raw_orders is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(f"ID: {rid} | 狀態: {status}")
    else:
        # 2. 嘗試用 int() 轉型；引發 ValueError 時為格式錯誤
        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(f"ID: {rid} | 狀態: {status}")
        else:
            # 3. 轉型成功，檢查是否符合 0 <= orders <= visits
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(f"ID: {rid} | 狀態: {status}")
            else:
                # 4. 其餘：有效
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                cvr = (orders / visits) if visits > 0 else None
                print(f"ID: {rid} | 狀態: {status} | 兌換次數: {orders} | 單筆轉換率: {cvr}")

overall_cvr = (total_orders / total_visits) if total_visits > 0 else None
print("-" * 65)
print(f"四類筆數統計：{counts}（總計：{sum(counts.values())} 筆）")
print(f"有效總到站人次：{total_visits}")
print(f"有效總兌換次數：{total_orders}")
print(f"有效資料加總轉換率：{overall_cvr}")

# ------------------------------------------
# 測試二：將 records[5]["visits"] 改成 3，重新從零統計
# ------------------------------------------
records[5]["visits"] = 3
print("=" * 65)
print("學號", student_id, "測試二", "R6設定", records[5])

counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    if raw_orders is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(f"ID: {rid} | 狀態: {status}")
    else:
        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(f"ID: {rid} | 狀態: {status}")
        else:
            if not (0 <= orders <= visits):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(f"ID: {rid} | 狀態: {status}")
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                cvr = (orders / visits) if visits > 0 else None
                print(f"ID: {rid} | 狀態: {status} | 兌換次數: {orders} | 單筆轉換率: {cvr}")

overall_cvr = (total_orders / total_visits) if total_visits > 0 else None
print("-" * 65)
print(f"四類筆數統計：{counts}（總計：{sum(counts.values())} 筆）")
print(f"有效總到站人次：{total_visits}")
print(f"有效總兌換次數：{total_orders}")
print(f"有效資料加總轉換率：{overall_cvr}")