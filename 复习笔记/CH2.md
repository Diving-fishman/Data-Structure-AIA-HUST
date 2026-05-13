# 📏 第2章 线性表

> **线性表 = n个类型相同的数据元素的有限序列**，是数据结构中最基本的结构。
> 这一章要掌握：顺序表和链表的实现、插入删除操作、两者的优缺点对比

---

## 1️⃣ 线性表的定义

### 1.1 基本概念

**线性表：** 由n(n≥0)个类型相同的数据元素组成的有限序列

```
一般形式：L = (a₁, a₂, a₃, ..., aₙ)

🌰 例子：
  (A, B, C, ..., Z)          ← 字母表
  (6, 17, 28, 50, 92, 188)  ← 数值序列
```

| 位置 | 元素 | 前驱 | 后继 |
|:----:|:----|:----:|:----:|
| 1 | a₁（首元） | 无 | a₂ |
| i | aᵢ | aᵢ₋₁ | aᵢ₊₁ |
| n | aₙ（尾元） | aₙ₋₁ | 无 |

### 1.2 线性结构的特点

```
① 存在唯一"第一个"数据元素
② 存在唯一"最后一个"数据元素
③ 除第一个外都有唯一前驱
④ 除最后一个外都有唯一后继
⑤ 元素类型相同
⑥ n=0时为空表
```

### 1.3 ADT定义

```
ADT List {
    数据对象：D = {aᵢ|aᵢ∈ElemSet, i=1,...,n, n≥0}
    数据关系：R = {<aᵢ₋₁,aᵢ>|i=2,...,n}
    基本操作：
        InitList(&L)         // 初始化
        DestroyList(&L)      // 销毁
        ListEmpty(L)         // 判空
        ListLength(L)        // 求长
        GetElem(L,i,&e)      // 取元素
        LocateElem(L,e)      // 定位
        ListInsert(&L,i,e)   // 插入 ⭐
        ListDelete(&L,i,&e)  // 删除 ⭐
        ...
} ADT List
```

---

## 2️⃣ 顺序表（数组实现）

### 2.1 什么是顺序表？

> **用地址连续的存储单元依次存储线性表的元素——也就是用数组实现**

```c
#define MAXSIZE 100
typedef struct {
    ElemType data[MAXSIZE];  // 数组（固定大小）
    int length;              // 当前表长
} SqList;
```

### 2.2 地址计算

```
第i个元素的存储位置：
  LOC(aᵢ) = LOC(a₁) + (i-1) × sizeof(ElemType)

🌰 例：int数组，首地址1000
  a₁: 地址1000
  a₂: 地址1004  （每个int占4字节）
  a₃: 地址1008
  ...

不管i=1还是i=1000，计算时间都一样！
→ 这就是"随机存取"——O(1)时间找到任意元素
```

### 2.3 顺序表的插入操作 ⭐

```c
Status ListInsert_Sq(SqList &L, int i, ElemType e) {
    // 在第i个位置插入e（i从1开始）
    if(i < 1 || i > L.length + 1)     // ① 检查i的合法性
        return ERROR;
    if(L.length >= MAXSIZE)            // ② 检查空间
        return ERROR;

    for(int j = L.length - 1; j >= i - 1; j--)
        L.data[j + 1] = L.data[j];    // ③ 从后往前移动元素

    L.data[i - 1] = e;                // ④ 插入新元素
    L.length++;                        // ⑤ 表长+1
    return OK;
}
```

**图解：在位置3插入99**
```
初始：[10] [20] [30] [40] [50]  length=5
              ↑ 插入99到位置3

第1步：[10] [20] [30] [40] [ ] [50]  50后移
第2步：[10] [20] [30] [ ] [40] [50]  40后移
第3步：[10] [20] [ ] [30] [40] [50]  30后移
第4步：[10] [20] [99] [30] [40] [50]  插入99

⚠️ 为什么从后往前移动？
如果从前往后移：data[2]=data[1] → data[3]=data[2] → ...
会把后面的数据都覆盖掉！
```

**时间复杂度分析：**
```
最好情况（表尾插入）：移动0次 → O(1)
最坏情况（表头插入）：移动n次 → O(n)
平均情况：移动n/2次 → O(n)
```

### 2.4 顺序表的删除操作

```c
Status ListDelete_Sq(SqList &L, int i, ElemType &e) {
    if(i < 1 || i > L.length)          // ① 检查合法性
        return ERROR;

    e = L.data[i - 1];                 // ② 保存被删元素

    for(int j = i; j < L.length; j++)
        L.data[j - 1] = L.data[j];     // ③ 从前往后移动

    L.length--;                         // ④ 表长-1
    return OK;
}
```

### 2.5 顺序表的特点总结

| 特点 | 说明 |
|:-----|:------|
| ✅ **随机存取** | 任意元素O(1)时间找到 |
| ✅ **存储密度高** | 只存数据，不存指针 |
| ✅ **空间连续** | 容易管理 |
| ❌ **插入删除慢** | 需要移动大量元素O(n) |
| ❌ **空间固定** | 无法动态增长 |

---

## 3️⃣ 链表（指针实现）

### 3.1 什么是链表？

> **用一组任意的存储单元存储数据元素，通过指针建立逻辑关系**

```c
typedef struct LNode {
    ElemType data;          // 数据域
    struct LNode *next;     // 指针域（指向下一个结点）
} LNode, *LinkList;
```

### 3.2 带头结点的单链表

```
带头结点的好处：
  L → [头结点|next] → [a₁|next] → [a₂|next] → ... → [aₙ|next] → NULL
  
  ① 头结点本身不存数据（或存表长等信息）
  ② 空表和非空表处理统一
  ③ 插入删除操作不用考虑首元结点的特殊情况
```

### 3.3 链表的核心操作

#### 查找（按位序）
```c
Status GetElem_L(LinkList L, int i, ElemType &e) {
    LinkList p = L->next;  // p指向第一个结点
    int j = 1;
    while(p && j < i) {     // 从前往后找
        p = p->next;
        j++;
    }
    if(!p || j > i) return ERROR;
    e = p->data;
    return OK;
}
```
**时间复杂度：** O(n)——必须从头遍历

#### 插入操作 ⭐
```c
Status ListInsert_L(LinkList &L, int i, ElemType e) {
    // ① 找到第i-1个结点
    LinkList p = L;
    int j = 0;
    while(p && j < i-1) { p = p->next; j++; }
    if(!p || j > i-1) return ERROR;

    // ② 创建新结点并插入
    LinkList s = (LinkList)malloc(sizeof(LNode));
    s->data = e;
    s->next = p->next;    // ③ 新结点指向原第i个结点
    p->next = s;          // ④ 第i-1个结点指向新结点
    return OK;
}
```

**💡 为什么步骤③必须在④之前？**
```
如果先④后③：
  p->next = s;   // p->next被覆盖，丢失了原第i个结点的地址
  s->next = p->next;  // s->next = s 自己！❌

正确顺序：
  s->next = p->next;  // 先：s保存原第i个结点的地址
  p->next = s;        // 后：让p指向新结点
```

#### 删除操作
```c
Status ListDelete_L(LinkList &L, int i, ElemType &e) {
    LinkList p = L;
    int j = 0;
    while(p->next && j < i-1) { p = p->next; j++; }
    if(!(p->next) || j > i-1) return ERROR;

    LinkList q = p->next;   // q指向被删结点
    p->next = q->next;      // 跳过q
    e = q->data;
    free(q);                // 释放空间
    return OK;
}
```

### 3.4 顺序表 vs 链表 ⭐

| 对比项 | 顺序表 | 链表 |
|:-------|:------|:------|
| **存储空间** | 静态分配，大小固定 | 动态分配，灵活 |
| **存取方式** | **随机存取** O(1) | **顺序存取** O(n) |
| **插入/删除** | O(n)（要移大量元素） | **O(1)**（改指针，找位置O(n)）|
| **存储密度** | 高（只存数据） | 低（多存指针） |
| **适用场景** | 查找多、增删少 | 增删多、查找少 |

> **口诀：顺序表"查快改慢"，链表"改快查慢"**

---

## 4️⃣ 其他链表

### 循环链表

> **最后一个结点的next指向头结点，形成一个环**

```c
// 判断循环链表是否到表尾
p->next != 头结点  // 不是表尾
p->next == 头结点  // 到了表尾
```

```
   L → [a₁] → [a₂] → ... → [aₙ] ┐
        ↑─────────────────────────┘

特点：从任意结点出发都能遍历全部
```

### 双向链表

```c
typedef struct DuLNode {
    ElemType data;
    struct DuLNode *prior;   // 前驱指针
    struct DuLNode *next;    // 后继指针
} DuLNode, *DuLinkList;
```

```
  NULL ← [头] ⇄ [a₁] ⇄ [a₂] ⇄ ... ⇄ [aₙ] → NULL
```

**双向链表的插入（在p之后插入s）：**
```c
s->prior = p;
s->next = p->next;
p->next->prior = s;  // 让原后继的前驱指向s
p->next = s;         // 让p的后继指向s
```

---

## ✏️ 【作业】

### 作业1：单链表插入（无头结点）

已知L是无表头结点的单链表，且P结点既不是首元结点也不是尾元结点，从下列答案中选择合适的语句序列。

**a. 在P结点后插入S结点：**

A. (4)(1) &emsp; B. (5)(12) &emsp; C. (9)(1)(6) &emsp; D. (7)(11)(8)(4)(1)

> **答案：A** `S->next=P->next; P->next=S;`

**b. 在P结点前插入S结点：**

A. (4)(1) &emsp; B. (5)(12) &emsp; C. (9)(1)(6) &emsp; **D. (7)(11)(8)(4)(1)**

> **答案：D** `Q=P; P=L; while(P->next!=Q) P=P->next; S->next=P->next; P->next=S;`
> 先找到P的前驱，然后插入

**c. 在表首插入S结点：**

A. (4)(1) &emsp; **B. (5)(12)** &emsp; C. (9)(1)(6) &emsp; D. (7)(11)(8)(4)(1)

> **答案：B** `S->next=L; L=S;`

**d. 在表尾插入S结点：**

A. (4)(1) &emsp; B. (5)(12) &emsp; **C. (9)(1)(6)** &emsp; D. (7)(11)(8)(4)(1)

> **答案：C** `while(P->next!=NULL) P=P->next; P->next=S; S->next=NULL;`

### 作业2：单链表操作（带头结点）

已知L是带表头结点的非空单链表，且P结点既不是首元结点也不是尾元结点。

**a. 删除P的直接后继结点：**
> 答案：(11) (3) (14) = `Q=P->next; P->next=P->next->next; free(Q);`

**b. 删除P的直接前驱结点：**
> 答案：(10) (12) (8) (11) (3) (14)

**c. 删除P结点：**
> 答案：(10) (12) (7) (3) (14)

**d. 删除首元结点：**
> 答案：(12) (11) (3) (14)

**e. 删除尾元结点：**
> 答案：(9) (11) (3) (14)

### 作业3：双向链表操作

已知P结点是某双向链表的中间结点。

**a. 在P后插入S：** (7) (12) (6) (3)
```
S->next=P->next; P->next->priou=S; S->priou=P; P->next=S;
```

**b. 在P前插入S：** (8) (13) (5) (4)

**c. 删除P的后继：** (15) (1) (11) (18)

**d. 删除P的前驱：** (16) (2) (10) (18)

**e. 删除P：** (14) (9) (17)
```
P->next->priou=P->priou; P->priou->next=P->next; free(P);
```

### 作业4：算法功能分析

**(1)** 以下算法的功能是什么？
```c
Status A(LinkedList L) {  // L是无表头结点的单链表
    if(L && L->next) {
        Q=L; L=L->next; P=L;
        while(P->next) P=P->next;
        P->next=Q; Q->next=NULL;
    }
    return OK;
}
```

<div class="q-ans">

**答案：** 如果L的长度不小于2，将L的**首元结点变成尾元结点**。
- Q=L保存原首元；L=L->next让新首元为原第二个结点
- 遍历到原尾元P，将P->next=Q（原首元接到末尾）
- Q->next=NULL 新尾元指向空
</div>

**(2)** 以下算法功能是什么？
```c
void BB(LNode *s, LNode *q) {
    p=s;
    while(p->next!=q) p=p->next;
    p->next = s;
}
void AA(LNode *pa, LNode *pb) {
    BB(pa,pb);
    BB(pb,pa);
}
```

<div class="q-ans">

**答案：** 将无表头结点单循环链表拆成**两个无表头结点单循环链表**。
- BB(pa,pb)将pa到pb之间的结点首尾相连形成环
- BB(pb,pa)将pb到pa之间的结点首尾相连形成环
</div>

### 作业5：删除区间内元素 ⭐⭐

线性表元素递增有序，单链表存储。删除表中所有值大于mink且小于maxk的元素。

```c
Status ListDelete_L(LinkList L, ElemType mink, ElemType maxk) {
    LinkList p, q, prev;
    if(mink >= maxk) return ERROR;

    p = L;
    prev = p;
    p = p->next;

    while(p && p->data < maxk) {
        if(p->data <= mink) {
            prev = p;          // 在范围内的不动，前驱跟进
            p = p->next;
        } else {
            prev->next = p->next;  // 跳过当前结点
            q = p;
            p = p->next;
            free(q);               // 释放空间
        }
    }
    return OK;
}
```

<div class="q-ans">

**分析：** 利用了有序递增的特性，只需扫描一次
- p->data ≤ mink → 继续前进（prev跟进）
- mink < p->data < maxk → 删除（prev不动）
- p->data ≥ maxk → 停止
- 时间复杂度：O(n)，空间：O(1)
</div>
- 一个表走完，另一个表剩余全部加入

**时间复杂度：** O(La.length + Lb.length) = O(m+n) ✅
</div>

---

## 🧠 本章口诀

```
线性表就是排一列，顺序链表两种实现
顺序表随机存取快，下标就直接算出地址
插入删除要移元素，平均移动n/2个
链表插入删除改指针，但找位置先遍历O(n)

两者各有优缺点，看场景来选择：
查多改少用顺序表，改多查少用链表

有序合并用双指针，谁小谁就放前头
一个走完另一个剩，全部加入就完成

循环链表尾连头，双向链表能前后走
头结点作用大，空表非表统一处理
```
