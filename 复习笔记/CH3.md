# 🗂️ 第3章 栈和队列

> **栈和队列是两种"操作受限"的线性表——只能在端点操作！**
> 栈：后进先出 LIFO | 队列：先进先出 FIFO

---

## 1️⃣ 栈（Stack）

### 1.1 什么是栈？

**定义：** 限定只在**栈顶**进行插入和删除的线性表

```
🌰 生活类比：一摞盘子 🍽️
  洗完盘子 → 叠在最上面（入栈Push）
  用盘子   → 从最上面拿（出栈Pop）
  后洗的盘子先被用 → 后进先出 LIFO！
```

### 1.2 栈的ADT

```
ADT Stack {
    数据对象：D = {aᵢ|aᵢ∈ElemSet, i=1,...,n, n≥0}
    数据关系：R = {<aᵢ₋₁,aᵢ>|i=2,...,n}
    基本操作：
        InitStack(&S)    // 初始化
        Push(&S, e)      // 入栈 ⭐
        Pop(&S, &e)      // 出栈 ⭐
        GetTop(S, &e)    // 取栈顶
        StackEmpty(S)    // 判空
}
```

### 1.3 顺序栈

```c
#define STACK_INIT_SIZE 100
#define STACKINCREMENT 10
typedef struct {
    SElemType *base;  // 栈底指针（固定）
    SElemType *top;   // 栈顶指针（指向栈顶的下一个位置）
    int stacksize;    // 当前容量
} SqStack;
```

**约定：**
```
top == base → 栈空
top - base  → 栈中元素个数
```

**图解：**
```
空栈：           有3个元素：
  base → [  ]      base → [a₁]
  top  → [  ]             [a₂]
                          [a₃]
                    top → [  ]  ← 栈顶下一个位置
```

#### 入栈操作
```c
Status Push(SqStack &S, SElemType e) {
    // 检查是否栈满
    if(S.top - S.base >= S.stacksize) {
        // 扩容
        S.base = (SElemType *)realloc(S.base,
            (S.stacksize + STACKINCREMENT) * sizeof(SElemType));
        if(!S.base) exit(OVERFLOW);
        S.top = S.base + S.stacksize;
        S.stacksize += STACKINCREMENT;
    }
    *S.top++ = e;    // ★ 先赋值，后移动指针
    return OK;
}
```

**图解：**
```
入栈99前：             入栈99后：
  base → [10]           base → [10]
         [20]                  [20]
  top → [  ]                 [99]  ← *S.top = 99
                        top → [  ]  ← S.top++
```

#### 出栈操作
```c
Status Pop(SqStack &S, SElemType &e) {
    if(S.top == S.base) return ERROR;  // 空栈
    e = *--S.top;    // ★ 先移动指针，后取值
    return OK;
}
```

**图解：**
```
出栈前：               出栈99后：
  base → [10]           base → [10]
         [20]                  [20]
  top → [99]            top → [  ]  ← --S.top
```

### 1.4 链栈

```c
typedef struct StackNode {
    SElemType data;
    struct StackNode *next;
} StackNode, *LinkStack;
```

**入栈（头插法）：**
```c
Status Push(LinkStack &S, SElemType e) {
    LinkStack p = (LinkStack)malloc(sizeof(StackNode));
    p->data = e;
    p->next = S;   // 新结点指向原栈顶
    S = p;         // 新结点成为栈顶
    return OK;
}
```

**出栈（删除头结点）：**
```c
Status Pop(LinkStack &S, SElemType &e) {
    if(!S) return ERROR;
    LinkStack p = S;
    e = p->data;
    S = S->next;   // 栈顶下移
    free(p);
    return OK;
}
```

---

## 2️⃣ 队列（Queue）

### 2.1 什么是队列？

**定义：** 限定在**队尾插入**、**队头删除**的线性表

```
🌰 生活类比：超市排队结账 🛒
  新来的顾客 → 队尾排队（入队EnQueue）
  结完账的顾客 → 队头离开（出队DeQueue）
  先来先服务 → 先进先出 FIFO！
```

### 2.2 顺序队列的问题

```
简单顺序队列：
  入队：rear++
  出队：front++

问题：front不断后移，前面的空间浪费了
      rear到了末尾，前面却有空间
      → "假溢出"
```

### 2.3 循环队列 ⭐⭐

**解决：** 把队列首尾相连，想象成一个环

```c
#define MAXQSIZE 100
typedef struct {
    QElemType *base;
    int front;   // 队头下标
    int rear;    // 队尾下标（指向队尾的下一个位置）
} SqQueue;
```

**四个核心公式（必须背！）：**

| 操作 | 公式 |
|:-----|:------|
| **入队** | `Q.rear = (Q.rear + 1) % MAXQSIZE` |
| **出队** | `Q.front = (Q.front + 1) % MAXQSIZE` |
| **队空** | `Q.front == Q.rear` |
| **队满** | `(Q.rear + 1) % MAXQSIZE == Q.front` |
| **队长** | `(Q.rear - Q.front + MAXQSIZE) % MAXQSIZE` |

**为什么牺牲一个空间？**
```
如果不牺牲：队空=队满=front==rear，无法区分
牺牲一个后：
  队空：front == rear
  队满：(rear+1)%M == front
  → 队满时实际上有M-1个元素
```

**图解（MAXQSIZE=8）：**
```
空队：                   3个元素：
  0  1  2  3  4  5  6  7    0  1  2  3  4  5  6  7
  ↑                       [a][b][c]
  front=rear=0             ↑        ↑
                          front=0   rear=3

满队（7个元素）：
  0  1  2  3  4  5  6  7
 [a][b][c][d][e][f][g]
 ↑                    ↑
front=0          rear=7

  (7+1)%8=0=front → 队满！
```

### 2.4 链队列

```c
typedef struct QNode {
    QElemType data;
    struct QNode *next;
} QNode, *QueuePtr;

typedef struct {
    QueuePtr front;  // 队头（删除端）
    QueuePtr rear;   // 队尾（插入端）
} LinkQueue;
```

```
  front              rear
    ↓                  ↓
  [头] → [a₁] → [a₂] → [aₙ] → NULL

入队：在rear后面加
出队：删除front后面的第一个结点
```

---

## ✏️ 【作业】

### 作业1：车厢调度（栈的经典应用）

若按铁道进行车厢调度（两侧均为单向行驶道）：
**(1)** 如果进站的车厢序列为123，则可能得到的出站车厢序列是什么？

<div class="q-ans">

**答案：** **123, 132, 213, 231, 321**（共5种，312不可能）
```
123：S(1)X S(2)X S(3)X → 1,2,3
132：S(1)X S(2)S(3)X X → 1,3,2
213：S(1)S(2)X X S(3)X → 2,1,3
231：S(1)S(2)X S(3)X X → 2,3,1
321：S(1)S(2)S(3)X X X → 3,2,1
312：不可能！3要先出则1,2已在栈中，但2必须在1之前出 ❌
```
(S=进栈, X=出栈)
</div>

**(2)** 如果进站序列为123456，能否得到435612和135426？为什么？

<div class="q-ans">

**答案：**
- **435612：不能！** 原因：4356出站说明12已在栈中，1不可能先于2出栈
- **135426：可以！** 操作序列：S(1)X S(2)S(3)X S(4)S(5)X X S(6)X X
  - 1进1出 → 2进3进3出 → 4进5进5出4出 → 6进6出2出
</div>

### 作业2：栈程序输出追踪

写出以下程序的输出结果：
```c
void main() {
    Stack S;
    char x, y;
    InitStack(S);
    x = 'c'; y = 'k';
    Push(S, x); Push(S, 'a'); Push(S, y);
    Pop(S, x); Push(S, 't'); Push(S, x);
    Pop(S, x); Push(S, 's');
    while(!StackEmpty(S)) { Pop(S, y); printf(y); }
    printf(x);
}
```

<div class="q-ans">

**逐步追踪：**
```
初始：x='c', y='k'
Push c → 栈:[c]
Push a → 栈:[c,a]
Push k → 栈:[c,a,k]
Pop→x='k'  → 栈:[c,a]     (x=k)
Push t    → 栈:[c,a,t]
Push k    → 栈:[c,a,t,k]   (Push(x) 此时x=k)
Pop→x='k' → 栈:[c,a,t]    (x=k)
Push s    → 栈:[c,a,t,s]
Pop→y=s → 输出s → 栈:[c,a,t]
Pop→y=t → 输出t → 栈:[c,a]
Pop→y=a → 输出a → 栈:[c]
Pop→y=c → 输出c → 栈:[]
printf(x) → 输出k（x最后是k）
```
**输出结果：stack** ✅
</div>

### 作业3：算法功能分析

**(1)** 以下算法的功能是什么？
```c
status algo1(Stack S) {
    int i, n, A[255];
    n = 0;
    while(!StackEmpty(S)) { n++; Pop(S, A[n]); }
    for(i=1; i<=n; i++) Push(S, A[i]);
}
```

<div class="q-ans">

**答案：** 栈中元素**逆置**。将栈中所有元素弹出到数组A，再按顺序压回栈中（逆序）。
</div>

**(2)** 以下算法的功能是什么？
```c
status algo2(Stack S, int e) {
    Stack T; int d;
    InitStack(T);
    while(!StackEmpty(S)) {
        Pop(S, d);
        if(d != e) Push(T, d);
    }
    while(!StackEmpty(T)) {
        Pop(T, d);
        Push(S, d);
    }
}
```

<div class="q-ans">

**答案：** 如果栈中存在元素e，将其**从栈中清除**。利用辅助栈T暂存非e的元素，最后再倒回S。
</div>

### 作业4：队列程序输出追踪

写出以下程序的输出结果：
```c
void main() {
    Queue Q; InitQueue(Q);
    char x = 'e', y = 'c';
    EnQueue(Q, 'h'); EnQueue(Q, 'r'); EnQueue(Q, y);
    DeQueue(Q, x); EnQueue(Q, x);
    DeQueue(Q, x); EnQueue(Q, 'a');
    while(!QueueEmpty(Q)) {
        DeQueue(Q, y); cout << y;
    }
    cout << x;
}
```

<div class="q-ans">

**逐步追踪：**
```
初始：x='e', y='c'
EnQ h  → 队列:[h]
EnQ r  → 队列:[h,r]
EnQ c  → 队列:[h,r,c]  (y='c')
DeQ→x='h' → 队列:[r,c]  (x='h')
EnQ h    → 队列:[r,c,h]  (x='h')
DeQ→x='r' → 队列:[c,h]  (x='r')
EnQ a    → 队列:[c,h,a]
DeQ→y=c 输出c → 队列:[h,a]
DeQ→y=h 输出h → 队列:[a]
DeQ→y=a 输出a → 队列:[]
cout<<x → 输出r（x最后为'r'）
```
**输出结果：char** ✅
（c → h → a → r）
</div>

### 作业5：队列逆置

简述以下算法的功能：
```c
void algo3(Queue &Q) {
    Stack S; int d;
    InitStack(S);
    while(!QueueEmpty(Q)) {
        DeQueue(Q, d);
        Push(S, d);
    }
    while(!StackEmpty(S)) {
        Pop(S, d);
        EnQueue(Q, d);
    }
}
```

<div class="q-ans">

**答案：** **队列逆置**。队列元素出队→入栈（逆序），再出栈→入队，实现队列反转。
利用栈"后进先出"特性将队列FIFO顺序反转。
</div>
    S.top++;      // 然后top指针+1
```
</div>

### 循环队列完整代码

```c
#define MAXQSIZE 100
typedef int QElemType;
typedef struct {
    QElemType *base;
    int front;
    int rear;
} SqQueue;

void InitQueue(SqQueue &Q) {
    Q.base = (QElemType *)malloc(MAXQSIZE * sizeof(QElemType));
    Q.front = Q.rear = 0;
}

int QueueLength(SqQueue Q) {
    return (Q.rear - Q.front + MAXQSIZE) % MAXQSIZE;
}

Status EnQueue(SqQueue &Q, QElemType e) {
    if((Q.rear + 1) % MAXQSIZE == Q.front)
        return ERROR;  // 队满
    Q.base[Q.rear] = e;
    Q.rear = (Q.rear + 1) % MAXQSIZE;
    return OK;
}

Status DeQueue(SqQueue &Q, QElemType &e) {
    if(Q.front == Q.rear) return ERROR;  // 队空
    e = Q.base[Q.front];
    Q.front = (Q.front + 1) % MAXQSIZE;
    return OK;
}
```

<div class="q-ans">

**📝 循环队列理解：**

**为什么用`(Q.rear + 1) % MAXQSIZE`来实现入队？**
```
假设MAXQSIZE=8，当前rear=7
如果再入队一个元素，rear应该回到0，而不是8（越界！）
(7+1) % 8 = 0 → 正好回到开头！✅

取模%是循环队列的精髓！
```

**🌰 推演：MAXQSIZE=5**

```
初始：front=0, rear=0   [ ][ ][ ][ ][ ]
入队a,b,c：             [a][b][c][ ][ ]
  front=0, rear=3          ↑        ↑

出队a,b：                       [c][ ][ ][ ][ ]
  front=2, rear=3              ↑  ↑

入队d,e：（注意rear从3→4→0）
  (3+1)%5=4 → d放4
  (4+1)%5=0 → e放0
                             [e][c][ ][ ][ ]
                               ↑  ↑
                           rear=0  front=2

队列长度 = (0-2+5)%5 = 3 ✅（有c,d,e三个元素）
```
</div>

---

## 🧠 本章口诀

```
栈是后进先出LIFO，队列先进先出FIFO
入栈赋值再上移*S.top++=e，出栈下移再取值e=*--S.top
循环队列取模走，牺牲一空间区分空满

栈的应用：函数调用、括号匹配、表达式求值
队列应用：打印队列、BFS搜索、消息缓冲

顺序栈链栈效率相同都是O(1)，看场景选择
空间确定用顺序，动态变化用链式
```
