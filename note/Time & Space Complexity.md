# Time Complexity（時間複雜度）

你的程式要跑多少步。

假設陣列有 n 個元素：

| 表示 | 意思 | 白話 |
|------|------|------|
| O(1) | 固定步數 | 不管資料多大，都一樣快 |
| O(n) | 跑 n 步 | 資料變 2 倍，時間變 2 倍 |
| O(n²) | 跑 n × n 步 | 資料變 2 倍，時間變 4 倍 |
| O(log n) | 每次砍一半 | 資料變 2 倍，只多 1 步 |

### 實際例子

```python
# O(n) — 走一遍
for num in nums:       # n 步
    print(num)

# O(n²) — 兩層迴圈
for i in nums:         # n 步
    for j in nums:     # 每步裡面又 n 步
        print(i, j)    # 總共 n × n 步
```

n = 10 萬的時候：
- O(n) = 10 萬步 → 可以
- O(n²) = 100 億步 → 超時

---

# Space Complexity（空間複雜度）

你的程式額外用了多少記憶體。

| 表示 | 意思 | 白話 |
|------|------|------|
| O(1) | 只用幾個變數 | 不管資料多大，額外記憶體固定 |
| O(n) | 開了一個跟資料一樣大的東西 | 資料越多，吃越多記憶體 |

### 實際例子

```python
# Space O(1) — 只用一個變數
total = 0
for num in nums:
    total += num

# Space O(n) — 開了一個 set，最多存 n 個東西
seen = set()
for num in nums:
    seen.add(num)
```
