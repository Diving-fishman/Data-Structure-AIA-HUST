# 🧊 第5章 数组和广义表

> **数组是线性表的推广，广义表是数组的推广**
> 本章重点：特殊矩阵的压缩存储、稀疏矩阵的快速转置

---

## 1️⃣ 数组

### 地址计算（行优先）

```
二维数组A[m][n]中A[i][j]的地址：
  LOC(i,j) = LOC(0,0) + (i×n + j) × L
  L = 每个元素字节数

🌰 A[3][4], L=4, 首地址1000
  A[1][2] = 1000 + (1×4 + 2) × 4 = 1024
```

---

## 2️⃣ 特殊矩阵压缩

| 矩阵 | 存储 | 从n²节省到 |
|:-----|:------|:----------|
| **对称矩阵** | 存下三角 | n(n+1)/2 |
| **三角矩阵** | 存一半+常数 | n(n+1)/2+1 |
| **三对角** | 每行3个 | 3n-2 |

---

## 3️⃣ 稀疏矩阵

### 三元组表示
```c
typedef struct { int i, j; ElemType e; } Triple;
typedef struct {
    Triple data[MAXSIZE+1];
    int mu, nu, tu;  // 行、列、非零元个数
} TSMatrix;
```

### 快速转置

**核心：** 用cpot数组记录每列第一个非零元在T中的位置

```c
Status FastTransposeSMatrix(TSMatrix M, TSMatrix &T) {
    T.mu = M.nu; T.nu = M.mu; T.tu = M.tu;
    int num[100]={0}, cpot[100];

    // ① 统计每列非零元个数
    for(int t=1; t<=M.tu; t++) num[M.data[t].j]++;

    // ② 计算每列第一个的位置
    cpot[1]=1;
    for(int col=2; col<=M.nu; col++)
        cpot[col] = cpot[col-1] + num[col-1];

    // ③ 扫描M，放到T的对应位置
    for(int p=1; p<=M.tu; p++) {
        int col = M.data[p].j;
        int q = cpot[col];
        T.data[q].i = M.data[p].j;
        T.data[q].j = M.data[p].i;
        T.data[q].e = M.data[p].e;
        cpot[col]++;  // 该列位置+1
    }
    return OK;
}
```

---

## 4️⃣ 广义表

**定义：** 元素可以是原子（不可分）或子表

```
A = ()       空表    长度0
B = (a,b)    原子    长度2
C = (a,(b,c))        长度2（一个原子+一个子表）
```

| 概念 | 含义 |
|:-----|:------|
| 长度 | 最外层元素个数 |
| 深度 | 括号嵌套最大层数（原子深度0，空表深度1）|

---

## ✏️ 【作业】

### 作业1：数组循环右移k位

设计一个算法，将数组A[n]中的元素A[0]至A[n-1]循环右移k位，并要求只用一个元素大小的附加存储，元素移动或交换次数为O(n)。

```c
// 解法1：利用"逆置"实现（推荐）
// 思想：(A'B')' = BA
void Reverse(ElemType A[], int l, int r) {
    while(l < r) {
        ElemType tmp = A[l];
        A[l] = A[r];
        A[r] = tmp;
        l++; r--;
    }
}

void RRMove_Reverse(ElemType A[], int k, int n) {
    if(k <= 0 || n <= 1) return;
    k = k % n;              // 处理k≥n的情况
    Reverse(A, 0, n-1);     // 整体逆置
    Reverse(A, 0, k-1);     // 逆置前k个
    Reverse(A, k, n-1);     // 逆置后n-k个
}
// 时间复杂度O(n)，空间复杂度O(1)
```

### 作业2：广义表操作

求下列广义表操作的结果：

| 题目 | 操作 | 结果 |
|:-----|:-----|:------|
| (1) | GetHead[(p, h, w)] | **p** |
| (2) | GetTail[(b, k, p, h)] | **(k, p, h)** |
| (3) | GetHead[((a, b), (c, d))] | **(a, b)** |
| (4) | GetTail[((a, b), (c, d))] | **((c, d))** |
| (5) | GetHead[GetTail[((a, b), (c, d))]] | **(c, d)** |
| (6) | GetTail[GetHead[((a, b), (c, d))]] | **((b))** |
| (7) | GetHead[GetTail[GetHead[((a, b), (c, d))]]] | **b** |
| (8) | GetTail[GetHead[GetTail[((a, b), (c, d))]]] | **((d))** |

> **记忆规则：**
> - `GetHead(L)` = 取表头（第一个元素）→ 结果可能是原子或子表
> - `GetTail(L)` = 取表尾（**除表头外的剩余元素构成的表**）→ **结果一定是表！**
> - 复合操作从**最内层括号**开始逐层向外

---

## 🧠 本章口诀

```
数组多维线性表，行优先存储要记牢
对称矩阵存一半，三角矩阵加常数
稀疏矩阵三元组，快速转置cpot辅助
广义表元素可子表，递归定义用处多

GetHead取表头可能是原子或子表
GetTail取表尾结果一定是表
```
