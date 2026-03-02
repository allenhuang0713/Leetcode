# Set — 記住「有沒有出現過」

只存值，不重複。

```python
seen = set()
seen.add(1)        # {1}
seen.add(2)        # {1, 2}
seen.add(1)        # {1, 2} ← 重複的自動忽略

1 in seen          # True
3 in seen          # False
```

用途：查某個東西存不存在

---

# Map（Python 叫 dict）— 記住「誰對應什麼」

存 key-value 配對。

```python
count = {}
count["apple"] = 3       # {"apple": 3}
count["banana"] = 5      # {"apple": 3, "banana": 5}

count["apple"]           # 3
"apple" in count         # True
```

用途：需要記住額外資訊的時候（出現幾次、對應的 index 等等）

---

# Python vs TypeScript 對照

| 用途 | TypeScript | Python |
|------|------------|--------|
| 存不重複的值 | `new Set()` | `set()` |
| 加入 | `.add(val)` | `.add(val)` |
| 查找 | `.has(val)` | `val in seen` |
| key-value | `new Map()` | `{}` (dict) |
| 取值 | `.get(key)` | `d[key]` |
| 查 key | `.has(key)` | `key in d` |

---

# 什麼時候用哪個

- 只需要知道「有沒有」 → **set**
- 需要知道「有沒有」+「對應什麼值」 → **dict**
