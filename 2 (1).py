# ==========================================
# 作業編號：HW11
# 題目：第 2 題｜再行銷邀請名單：預算不夠時，還要繼續看嗎？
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
# 第二題原始資料設定
# ------------------------------------------
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                    "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                    "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                    "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                    "unsubscribed": False},
]

# ------------------------------------------
# 測試一：MAX_SENDS = 3
# ------------------------------------------
MAX_SENDS = 3
print("=" * 60)
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)

# 初始化累加器、名單與索引
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    # 1. 成功發送人數達 MAX_SENDS，立即 break，後面的名單不再檢查
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    pid = person["id"]
    cost = person["cost"]
    unsub = person["unsubscribed"]

    # 更新索引與已檢查筆數（確保 continue 前已更新，避免無窮迴圈）
    i += 1
    checked += 1

    # 2. 若這個 ID 已在成功發送名單：記錄 重複，continue
    if pid in sent_ids:
        status = "重複"
        print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
        continue

    # 3. 若 unsubscribed 為 True：記錄 已退訂，continue
    if unsub:
        status = "已退訂"
        print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
        continue

    # 4. 若成本大於剩餘預算：記錄 預算不足，continue
    if cost > remaining:
        status = "預算不足"
        print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
        continue

    # 5. 其餘記錄 已發送、扣成本、把 ID 加入成功名單
    status = "已發送"
    remaining -= cost
    sent_ids.append(pid)
    print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("-" * 60)
print(f"成功 ID 清單：{sent_ids}")
print(f"總花費：{total_spent} | 剩餘預算：{remaining} | 實際檢查筆數：{checked} | 未檢查筆數：{unchecked}")

# ------------------------------------------
# 測試二：只調整 MAX_SENDS = 4（重設所有狀態）
# ------------------------------------------
MAX_SENDS = 4
print("=" * 60)
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)

# 從完整預算、空成功名單、索引 0、檢查筆數 0 重新開始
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

    i += 1
    checked += 1

    if pid in sent_ids:
        status = "重複"
        print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
        continue

    if unsub:
        status = "已退訂"
        print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
        continue

    if cost > remaining:
        status = "預算不足"
        print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")
        continue

    status = "已發送"
    remaining -= cost
    sent_ids.append(pid)
    print(f"ID: {pid} | 狀態: {status} | 剩餘預算: {remaining} | 累計成功人數: {len(sent_ids)}")

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("-" * 60)
print(f"成功 ID 清單：{sent_ids}")
print(f"總花費：{total_spent} | 剩餘預算：{remaining} | 實際檢查筆數：{checked} | 未檢查筆數：{unchecked}")