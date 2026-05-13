# 🔤 第4章 串

> **串 = 字符串——非数值处理的核心对象**
> 从朴素匹配 O(m×n) 到 KMP O(m+n) 的进化
> 重点：**串的存储结构、KMP模式匹配算法、next数组的手工计算** ⭐⭐

---

## 1️⃣ 串的基本概念

### 1.1 什么是串？

**定义：** 零个或多个字符组成的有限序列，也称字符串

```
记作：S = "a₁a₂...aₙ" (n≥0)

🌰：
  S₁ = "Hello"      ← 长度5
  S₂ = ""           ← 空串，长度0（NULL）
  S₃ = " "          ← 空格串，长度1（≠空串！）
  S₄ = "WUHAN"
  S₅ = "WU HAN"     ← 注意空格也是字符
```

### 1.2 术语

| 术语 | 含义 | 🌰 |
|:-----|:------|:----|
| **串长** | 字符个数 | "WUHAN"长度5 |
| **空串** | 长度为0的串"" | ≠空格串 |
| **空格串** | 由空格组成的串 | " "长度为1 |
| **子串** | 串中连续字符组成的子序列 | "WU"是"WUHAN"的子串 |
| **主串** | 包含子串的串 | — |
| **位置** | 字符在串中的序号（从1开始） | "WUHAN"中N的位置=5 |

### 1.3 串的相等

两个串相等 ⇔ 长度相等且对应位置字符相等

### 1.4 串的操作（最小操作子集）

```
StrAssign:    赋值
StrCompare:   比较
StrLength:    求长度
Concat:       连接
SubString:    求子串

基于这些可以实现子串查找定位：
Index(S, T, pos) = 在主串S中从pos开始找子串T首次出现位置
```

---

## 2️⃣ 串的存储结构

### 2.1 定长顺序存储

```c
#define MAXSTRLEN 255
typedef unsigned char SString[MAXSTRLEN + 1];
// SString[0]存放串长
```

**连接操作（考虑截断）：**
```c
Status Concat(SString &T, SString S1, SString S2) {
    if(S1[0] + S2[0] <= MAXSTRLEN) {           // 未超长
        T[1..S1[0]] = S1[1..S1[0]];
        T[S1[0]+1..S1[0]+S2[0]] = S2[1..S2[0]];
        T[0] = S1[0] + S2[0];
    } else if(S1[0] < MAXSTRLEN) {             // 部分截断
        // 将S2的前MAXSTRLEN-S1[0]个字符连接到S1后面
        ...
    }
    return OK;
}
```

### 2.2 堆分配存储

```c
typedef struct {
    char *ch;        // 动态分配的字符数组
    int length;      // 串长
} HString;
```

**连接操作（动态分配）：**
```c
Status Concat(HString &T, HString S1, HString S2) {
    if(T.ch) free(T.ch);                     // 释放旧空间
    if(!(T.ch = (char*)malloc((S1.length + S2.length) * sizeof(char))))
        exit(OVERFLOW);
    T.ch[0..S1.length-1] = S1.ch[0..S1.length-1];
    T.length = S1.length + S2.length;
    T.ch[S1.length..T.length-1] = S2.ch[0..S2.length-1];
    return OK;
}
```

**插入操作：**
```c
Status StrInsert(HString &S, int pos, HString T) {
    if(pos < 1 || pos > S.length + 1) return ERROR;
    if(T.length) {
        if(!(S.ch = (char*)realloc(S.ch, (S.length + T.length) * sizeof(char))))
            exit(OVERFLOW);
        for(int i = S.length - 1; i >= pos - 1; i--)
            S.ch[i + T.length] = S.ch[i];   // 后移
        S.ch[pos-1..pos-2+T.length] = T.ch[0..T.length-1];
        S.length += T.length;
    }
    return OK;
}
```

### 2.3 块链存储

```c
#define CHUNKSIZE 80
typedef struct Chunk {
    char ch[CHUNKSIZE];        // 数据块
    struct Chunk *next;        // 下一块指针
} Chunk;

typedef struct {
    Chunk *head, *tail;        // 头尾指针
    int curlen;                // 当前长度
} LString;
```

---

## 3️⃣ 模式匹配算法 ⭐⭐

### 3.1 BF算法（朴素匹配）

**思想：** 主串从pos开始，模式串从1开始，逐个比较；失败则主串回溯

```c
int Index_BF(SString S, SString T, int pos) {
    int i = pos, j = 1;
    while(i <= S[0] && j <= T[0]) {
        if(S[i] == T[j]) { i++; j++; }
        else { i = i - j + 2; j = 1; }   // i回溯
    }
    if(j > T[0]) return i - T[0];         // 匹配成功
    return 0;
}
```

```
🌰 S="abbaba", T="aba"
  第1趟：S: a b b a b a    i=3,j=3失配
         T: a b a
         → i回溯到2，j回1
  第2趟：S: a b b a b a    i=2,j=1失配
         T:   a b a
         → i=3,j=1
  第3趟：S: a b b a b a    i=5,j=3失配
         T:     a b a
         → i=4,j=1
  第4趟：S: a b b a b a    i=6,j=2失配
         T:       a b a
  → 失败（i回溯到7 > S[0]）

最坏情况：O(m×n)
低效原因：每次失配都要回溯主串指针i
```

### 3.2 KMP算法 ⭐⭐⭐

**核心思想：** 主串指针i**不回溯**！利用next数组跳过无用比较

```
S          s₁ ... siⱼ₊₁ siⱼ₊₂ ... si₋₁ si ╳
                         ║     ║      ║
T                   p₁   p₂ ... pⱼ₋₁  pⱼ

失配时，已知 siⱼ₊₁...si₋₁ = p₁...pⱼ₋₁
如果 p₁...pₖ₋₁ = pⱼ₋ₖ₊₁...pⱼ₋₁
则下一轮可直接用 pₖ 与 si 比较！
```

```c
int Index_KMP(SString S, SString T, int pos) {
    int i = pos, j = 1;
    int next[255];
    get_next(T, next);

    while(i <= S[0] && j <= T[0]) {
        if(j == 0 || S[i] == T[j]) { i++; j++; }
        else j = next[j];           // i不回溯，j跳！
    }
    if(j > T[0]) return i - T[0];
    return 0;
}
```

### 3.3 next数组手动计算 ⭐⭐

**next[j]的含义：** 当T[j]与S[i]失配时，j应该跳到的位置

**手工方法：**
```
next[1] = 0（规定）
next[2] = 1（规定）
对j>2：next[j] = 前j-1个字符的最长相等前后缀长度 + 1
```

**🌰 T = "abaabcac"**

```
j=1: next[1]=0
j=2: next[2]=1
j=3: "ab" → 前缀{a} 后缀{b} → 最长=0 → +1=1 → next[3]=1
j=4: "aba" → 前缀{a,ab} 后缀{a,ba} → 最长"a"=1 → +1=2 → next[4]=2
j=5: "abaa" → 前缀{a,ab,aba} 后缀{a,aa,baa} → 最长"a"=1 → +1=2 → next[5]=2
j=6: "abaab" → 前缀{a,ab,aba,abaa} 后缀{b,ab,aab,baab} → 最长"ab"=2 → +1=3 → next[6]=3
j=7: "abaabc" → 前缀{a,ab,aba,abaa,abaab} 后缀{c,bc,abc,aabc,baabc} → 最长""=0 → +1=1 → next[7]=1
j=8: "abaabca" → 前缀{a,ab,aba,abaa,abaab,abaabc} 后缀{a,ca,bca,abca,aabca,baabca} → 最长"a"=1 → +1=2 → next[8]=2

结果：
  j    | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8
  T    | a | b | a | a | b | c | a | c
  next | 0 | 1 | 1 | 2 | 2 | 3 | 1 | 2
```

### 3.4 KMP匹配过程演示

```
🌰 S="acabaabaabcacaabc", T="abaabcac"

第1趟：S: a c a b a a b a a b c a c a a b c
       T: a b a a b c a c
          ╳ j=2 → next[2]=1 → j跳到1
       
第2趟：S: a c a b a a b a a b c a c a a b c
       T:   a b a a b c a c
          ╳ j=1 → j=0 → i+1, j=1
       
第3趟：S: a c a b a a b a a b c a c a a b c
       T:     a b a a b c a c
                              ╳ j=6 → next[6]=3 → j跳到3
       
第4趟：S: a c a b a a b a a b c a c a a b c
       T:         (a b) a a b c a c
                            ← 匹配成功！
```

### 3.5 next数组的递推求法

```
已知next[1]=0, ..., next[j]=k，求next[j+1]：

① 判断 pⱼ 是否等于 pₖ
② 若相等 → next[j+1] = k+1
③ 若不相等 → k = next[k]，回到①
```

```c
void get_next(SString T, int next[]) {
    int i = 1, j = 0;
    next[1] = 0;
    while(i < T[0]) {
        if(j == 0 || T[i] == T[j]) {
            i++; j++; next[i] = j;
        } else {
            j = next[j];
        }
    }
}
```

### 3.6 KMP vs BF 对比

| 对比项 | BF算法 | KMP算法 |
|:-------|:-------|:--------|
| 主串指针 | **回溯** | **不回溯** |
| 时间复杂度 | O(m×n) | **O(m+n)** |
| 空间复杂度 | O(1) | O(m)（存next数组） |
| 额外开销 | 无 | 需计算next数组 |
| 适用场景 | 小规模字符串 | 大规模、重复匹配 |

---

## 4️⃣ 串的基本操作实现（基于最小操作子集）

```c
int Index(String S, String T, int pos) {
    // 返回子串T在主串S中第pos个字符之后首次出现的位置
    if(pos > 0) {
        int n = StrLength(S), m = StrLength(T), i = pos;
        while(i <= n - m + 1) {
            String sub;
            SubString(sub, S, i, m);     // 取S从i开始长为m的子串
            if(StrCompare(sub, T) != 0) ++i;
            else return i;
        }
    }
    return 0;
}
```

---

## ✏️ 【作业】

### 作业1

设有两个串p和q，求q在p中首次出现的位置的运算称为 **模式匹配** 。

A. 串连接 &emsp; B. 模式匹配 &emsp; C. 求子串 &emsp; D. 字符匹配

> **答案：B**  
> 模式匹配就是子串定位操作，在主串中找子串首次出现的位置。

### 作业2

**空串**是指 **长度为零的串（""）** ，**空格串**是指 **由空格字符组成的串（如" "）** 。

> **区别记忆：**
> | 对比 | 空串 | 空格串 |
> |:-----|:-----|:--------|
> | 长度 | 0 | ≥1 |
> | 内容 | 无字符 | 空格字符 |
> | C语言表示 | `""` | `" "` |
> | haskell/其他表示 | `NULL` | `" "` |

---

## 🧠 本章口诀

```
串就是字符串，空串长度0不是空格

BF匹配O(m×n) — 主串指针要回溯
KMP核心O(m+n) — i不回溯j跳next数组

next[1]=0, next[2]=1
next[j] = 最长相等前后缀+1
递推求法：比较pj和pk，相等next=j+1，不等k=next[k]
```
