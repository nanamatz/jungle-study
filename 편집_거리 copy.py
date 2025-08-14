    src = input()
    dest = input()
    n, m = len(src), len(dest)

    # 거리 테이블 (2줄만 사용해서 메모리 절약)
    dp = [[0] * (m + 1) for _ in range(2)]

    # 경로 테이블 (편집 연산만 저장)
    path = [[''] * (m + 1) for _ in range(n + 1)]

    # 초기화
    for j in range(1, m + 1):
        dp[0][j] = j
        path[0][j] = 'a'
    for i in range(1, n + 1):
        dp[i % 2][0] = i
        path[i][0] = 'd'
    print(dp)

    # DP 계산
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if src[i - 1] == dest[j - 1]:
                dp[i % 2][j] = dp[(i - 1) % 2][j - 1]
                path[i][j] = 'c'
            else:
                # 세 가지 연산 중 최소 비용 선택
                candidates = [
                    (dp[(i - 1) % 2][j - 1] + 1, 'm'),  # 수정
                    (dp[(i - 1) % 2][j] + 1, 'd'),      # 삭제
                    (dp[i % 2][j - 1] + 1, 'a')         # 삽입
                ]
                dp[i % 2][j], path[i][j] = min(candidates)

    # 역추적
    i, j = n, m
    ops = []
    while i > 0 or j > 0:
        op = path[i][j]
        ops.append((op, dest[j - 1] if j > 0 else ''))
        if op == 'c' or op == 'm':
            i -= 1
            j -= 1
        elif op == 'd':
            i -= 1
        elif op == 'a':
            j -= 1

    # 출력
    for op, ch in reversed(ops):
        print(f"{op} {ch}")
