src = input()
dest = input()
n, m = len(src), len(dest)

dp = [[0] * (m + 1) for _ in range(n + 1)]

# 초기값
for i in range(n + 1):
    dp[i][0] = i
for j in range(m + 1):
    dp[0][j] = j

# DP 테이블 채우기
for i in range(1, n + 1):
    for j in range(1, m + 1):
        if src[i - 1] == dest[j - 1]:
            dp[i][j] = dp[i - 1][j - 1]
        else:
            dp[i][j] = min(
                dp[i - 1][j - 1] + 1,  # 수정
                dp[i - 1][j] + 1,      # 삭제
                dp[i][j - 1] + 1       # 삽입
            )

# 역추적 (추가 메모리 없음)
i, j = n, m
ops = []
while i > 0 or j > 0:
    if i > 0 and j > 0 and src[i - 1] == dest[j - 1]:
        ops.append(('c', dest[j - 1]))
        i -= 1
        j -= 1
    elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
        ops.append(('m', dest[j - 1]))
        i -= 1
        j -= 1
    elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
        ops.append(('d', src[i - 1]))
        i -= 1
    else:
        ops.append(('a', dest[j - 1]))
        j -= 1

# 출력
for op, ch in reversed(ops):
    print(f"{op} {ch}")
