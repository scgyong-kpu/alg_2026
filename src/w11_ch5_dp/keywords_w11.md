# Week 11 — Dynamic Programming (11주차 동적 계획법)

## Dynamic Programming Basics (동적 계획법 기초)

- subproblem (부분 문제) — 원래 문제를 풀 때 결과를 재사용할 수 있는 작은 문제
- overlapping subproblems (중복되는 부분 문제) — 같은 작은 문제가 여러 후보를 계산하는 과정에서 반복해서 나타나는 성질
- optimal substructure (최적 부분 구조) — 전체 문제의 최적해를 구성하는 데 부분 문제의 최적해를 사용할 수 있는 성질
- state (상태) — 부분 문제를 구별하는 데 필요한 정보. 배낭의 경우 고려한 물건 수와 현재 용량을 함께 사용함
- base case (기저 조건) — 더 작은 상태 없이 곧바로 알 수 있는 값. 예를 들어 금액 0을 만드는 데 필요한 동전 수는 0개
- transition / recurrence (전이 / 점화식) — 이미 계산한 상태를 사용해 다음 상태의 값을 구하는 규칙
- bottom-up tabulation (상향식 표 채우기) — 점화식에 필요한 이전 상태가 먼저 계산되도록 순서를 정해 표를 채우는 방법
- reconstruction (해 복원) — 저장한 선택을 거꾸로 따라가 최적값을 만드는 경로, 괄호 순서, 물건 또는 동전 조합을 구하는 과정

## Floyd–Warshall (플로이드–워셜)

[플로이드–워셜 실습 코드](ch5_1_floyd_warshall.py)

- all-pairs shortest paths (모든 정점 쌍 최단 경로) — 모든 출발점과 도착점 쌍 사이의 최단 거리를 구하는 문제
- distance matrix (거리 행렬) — `dist[i][j]`는 현재 알려진 `i`에서 `j`까지의 가장 짧은 거리. 대각선은 0, 나머지는 무한대로 시작하고 직접 간선의 가중치를 기록함
- intermediate vertex (경유 정점) — 출발점과 도착점 사이에 지나갈 수 있게 허용한 정점. 반복 변수 `k`를 바깥 루프에 두어 `0`부터 `k`까지 차례대로 허용함
- distance update (거리 갱신) — `dist[i][k] + dist[k][j]`가 기존 `dist[i][j]`보다 작으면 값을 바꿈
- next hop (다음 정점) — `next_hop[i][j]`는 `i`에서 `j`로 갈 때 처음 방문할 정점. `k`를 거치는 경로로 개선되면 `next_hop[i][k]`를 기록함
- negative edge / negative cycle (음수 간선 / 음수 사이클) — 음수 가중치 간선은 허용함. 가중치 합이 음수인 사이클을 반복할 수 있으면 해당 경로의 비용을 계속 줄일 수 있으므로, 실습은 음수 사이클이 없다고 가정함
- complexity (복잡도) — 정점 수가 `n`개면 경유 정점, 출발점, 도착점에 대한 세 루프가 있어 시간 `O(n^3)`, 두 행렬의 공간 `O(n^2)`

## Matrix Multiplication (행렬 곱셈)

[행렬 곱셈 실습 코드](ch5_2_matrix_mult.py)

- matrix dimensions (행렬의 크기) — `p × q`는 행이 `p`개, 열이 `q`개라는 뜻
- conformable dimensions (곱셈 가능한 크기) — 왼쪽 행렬의 열 수와 오른쪽 행렬의 행 수가 같아야 함. `(p × q)(q × r)`의 결과는 `p × r`
- dot product (내적) — 결과의 `(i, j)`는 왼쪽 행렬의 `i`번째 행과 오른쪽 행렬의 `j`번째 열의 대응 원소를 곱한 뒤 더한 값
- scalar multiplication count (스칼라 곱셈 횟수) — 실습의 기본 알고리즘은 결과 칸 `p × r`개마다 `q`번 곱하므로 총 `p × q × r`번 곱함
- associativity (결합법칙) — 차원이 맞으면 `(AB)C`와 `A(BC)`의 결과가 같음. 중간 행렬 크기와 곱셈 횟수는 달라질 수 있음

## Matrix Chain Multiplication (연쇄 행렬 곱셈)

[연쇄 행렬 곱셈 실습 코드](ch5_3_chained_matrix_mult.py)

- parenthesization (괄호 묶음) — 행렬의 입력 순서를 유지한 채 어느 부분부터 곱할지 정하는 방법
- dimension array (차원 배열) — 실습의 `sizes[i]`, `sizes[i+1]`은 행렬 `Ai`의 행 수와 열 수
- interval state (구간 상태) — `cost[i][j]`는 `Ai`부터 `Aj`까지 곱하는 데 필요한 최소 스칼라 곱셈 횟수. 행렬 하나만 있는 `cost[i][i]`는 0
- split point (분할 위치) — 마지막 곱셈의 왼쪽 구간을 `[i..mid]`, 오른쪽 구간을 `[mid+1..j]`로 나누는 `mid`
- split cost (분할 비용) — 왼쪽과 오른쪽 구간의 최소 비용에 두 결과 행렬을 곱하는 비용 `sizes[i] × sizes[mid+1] × sizes[j+1]`을 더한 값
- increasing interval length (짧은 구간부터 계산) — 짧은 구간을 먼저 채워야 긴 구간의 분할 비용을 계산할 때 두 부분의 비용을 사용할 수 있음
- split table (분할 위치 표) — `split[i][j]`에 최소 비용을 얻은 구간의 마지막 분할 위치를 저장함. 재귀적으로 따라가 최적 괄호 묶음을 복원함
- complexity (복잡도) — 행렬 `n`개에 대해 구간은 `O(n^2)`개이고 구간당 최대 `O(n)`개 분할을 비교하므로 시간 `O(n^3)`, 공간 `O(n^2)`

## 0–1 Knapsack (0–1 배낭)

[0–1 배낭 실습 코드](ch5_4_knapsack.py)

- 0–1 choice (0–1 선택) — 물건을 통째로 담거나 건너뜀. 각 물건은 최대 한 번만 담을 수 있음
- capacity constraint (용량 제약) — 선택한 물건의 무게 합이 배낭의 용량 이하여야 함. 목표는 선택한 물건의 가치 합을 최대화하는 것
- value table (가치 표) — `best[i][w]`는 앞에서부터 물건 `i`개를 고려할 때 용량 `w`에서 얻는 최대 가치
- take or skip (담기 또는 건너뛰기) — 현재 물건의 무게가 용량 이하면 두 경우를 비교함. 건너뛰면 `best[i-1][w]`, 담으면 `best[i-1][w-weight] + value`
- previous row (이전 행) — 현재 물건을 담을 때도 `i-1`행을 조회하므로 같은 물건을 여러 번 선택하지 않음
- choice table (선택 표) — `take[i][w]`는 해당 상태에서 물건을 담았는지 기록함. 표를 거꾸로 따라가며 담은 물건의 무게만 남은 용량에서 뺌
- pseudopolynomial time (의사다항 시간) — 물건 수가 `n`, 정수 용량이 `W`이면 이 구현의 시간과 공간은 `O(nW)`. 용량을 적는 데 필요한 비트 수에 대해서는 다항 시간이라고 볼 수 없음

## Minimum Coin Change (최소 동전 교환)

[최소 동전 교환 실습 코드](ch5_5_coins.py)

- exact amount (정확한 목표 금액) — 선택한 동전의 값 합이 목표 금액과 같아야 함
- unbounded reuse (동전 재사용) — 같은 종류의 동전을 필요한 만큼 사용할 수 있음
- count table (동전 수 표) — `count[money]`는 해당 금액을 정확히 만드는 데 필요한 최소 동전 수. `count[0] = 0`이고 다른 값은 무한대로 시작함
- last coin (마지막 동전) — 금액 `money`를 만들 때 값이 `coin`인 동전을 마지막에 추가하면 후보 동전 수는 `count[money - coin] + 1`
- ascending amount order (금액 오름차순) — 동전의 값이 양수이므로 현재 금액보다 작은 상태를 먼저 계산함. 같은 종류를 여러 번 쓰는 조합도 이 방식으로 만들 수 있음
- unreachable amount (만들 수 없는 금액) — 모든 동전을 고려한 뒤에도 `count[money]`가 무한대인 금액
- coin reconstruction (동전 조합 복원) — `last_coin[money]`에 기록한 동전을 목표 금액부터 차례대로 빼서 0까지 거슬러 올라감
- complexity (복잡도) — 목표 금액이 `A`, 동전 종류가 `c`개면 시간 `O(Ac)`, 공간 `O(A)`
