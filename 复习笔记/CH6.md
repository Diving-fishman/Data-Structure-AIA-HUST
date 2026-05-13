# 🌳 第6章 树和二叉树

> **树 = 一对多的层次结构——数据结构中最承上启下的一章！**
> 串起线性结构（栈/队列/数组）→ 迈向图结构
> 重点：**二叉树遍历（递归/非递归）、线索化、Huffman编码、二叉排序树**

---

## 1️⃣ 树的基本概念

### 1.1 什么是树？

**定义：** n(n≥0)个结点的有限集合T。

- n=0 → **空树**
- n>0 → 有且仅有一个**根结点(root)**
- 其余结点分为m(m>0)个**互不相交**的有限集 T₁,T₂,...,Tₘ，每个集合本身又是一棵树，称为根的**子树(subtree)**

> 💡 **递归定义！** 树的定义中又用到了树的概念——这是树的固有特性

```
🌰 树的例子：
        A          ← 根
     ┌─┼─┐
     B C D        ← 子树T₁,T₂,T₃
    ┌┴┐  ┌┴┐
    E F  G H
      ↑
    叶子结点(度=0)
```

**特点：**
- 树中至少有一个结点——根
- 树中各子树是互不相交的集合

### 1.2 基本术语 ⭐

| 术语 | 含义 | 🌰 上例 |
|:-----|:------|:--------|
| **结点** | 数据元素+若干指向子树的分支 | A,B,C,... |
| **度(degree)** | 结点拥有的子树数 | A的度=3 |
| **叶子(leaf)** | 度为0的结点 = 终端结点 🌿 | F,G,H |
| **分支结点** | 度≠0的结点 = 非终端结点 | A,B,C |
| **树的度** | 树内各结点度的**最大值** | 上例=3 |
| **孩子(child)** | 结点子树的根 | A的孩子=B,C,D |
| **双亲(parent)** | 孩子结点的上层结点 | B的双亲=A |
| **兄弟(sibling)** | 同一双亲的孩子互称 | B,C,D为兄弟 |
| **祖先** | 从根到该结点路径上的所有结点 | E的祖先=A,B |
| **子孙** | 以某结点为根的子树中任一结点 | A的子孙=B,C,D,E,F,G,H |
| **层次(level)** | 根=1，根的孩子=2，依次类推 | A在第1层 |
| **深度(depth)** | 树中结点的最大层次 = 高度 | 上例=3 |
| **堂兄弟** | 双亲在同一层的非兄弟结点 | E和G是堂兄弟 |
| **有序树** | 子树从左到右有次序（不能互换）| — |
| **无序树** | 子树可互换顺序 | — |
| **森林(forest)** | m≥0棵互不相交的树的集合 | — |

> 🌰 **完整术语示例：**
> ```
>         A  (度=3, 层次=1)
>        /|\
>       / | \
>      B  C  D  (度: B=2, C=0, D=1, 层次=2)
>     / \    \
>    E   F    G  (度: E=0, F=0, G=0, 层次=3)
>    
> 叶子: C, E, F, G
> 树的度 = max{3,2,1,0} = 3
> 深度 = 3
> 兄弟: B,C,D 是兄弟; E,F 是兄弟
> 堂兄弟: E 和 G 是堂兄弟（双亲B和D同层）
> ```

---

## 2️⃣ 二叉树 ⭐⭐⭐

### 2.1 定义

**二叉树：** n(n≥0)个结点的有限集，或为空树(n=0)，或由**一个根结点**和两棵分别称为**左子树**和**右子树**的互不相交的二叉树构成。

**特点：**
- 每个结点至多有两棵子树（度 ≤ 2）
- 子树有**左右之分**，次序不能颠倒

> 注意：二叉树 ≠ 度为2的树！二叉树的左右子树有严格区分

### 2.2 二叉树的性质（5条必考！）⭐⭐

| 性质 | 内容 | 说明 |
|:-----|:------|:------|
| **①** | 第i层最多 **2^(i-1)** 个结点 (i≥1) | 即满二叉树时每层的结点数 |
| **②** | 深度k最多 **2^k - 1** 个结点 (k≥1) | 满二叉树的总结点数 |
| **③ ⭐** | **n₀ = n₂ + 1** | **叶子数 = 度为2的结点数 + 1** |
| **④** | 完全二叉树深度 = **⌊log₂n⌋ + 1** | 用于计算完全二叉树高度 |
| **⑤ ⭐** | 完全二叉树**层序编号**的性质 | 双亲⌊i/2⌋, 左孩2i, 右孩2i+1 |

**性质③证明（重要）：**
```
n = n₀ + n₁ + n₂         (总结点数)
B = n - 1                 (分支数 = 总结点数-1，除根外每结点有一分支进入)
B = n₁ + 2n₂          (度为1的结点射出1条分支，度为2的射出2条)
=> n₀ + n₁ + n₂ - 1 = n₁ + 2n₂
=> n₀ = n₂ + 1         ✅ 叶子结点数 = 度为2的结点数 + 1
```

**性质⑤详解（完全二叉树层序编号）：**
```
编号规则：从上到下、从左到右编号1~n
对结点 i (1 ≤ i ≤ n)：
  (1) i = 1 → 根，无双亲
      i > 1 → 双亲 = ⌊i/2⌋
  (2) 2i > n → 无左孩子
      2i ≤ n → 左孩子 = 2i
  (3) 2i+1 > n → 无右孩子
      2i+1 ≤ n → 右孩子 = 2i+1
```

### 2.3 满二叉树与完全二叉树

**满二叉树：**
- 深度k，有**2^k - 1**个结点
- 每一层结点数都是最大结点数
```
        ①
      ┌─┴─┐
      ②   ③
    ┌┴┐ ┌┴┐
    ④ ⑤ ⑥ ⑦
```

**完全二叉树：**
- 深度k，有n个结点
- 每个结点与同深度满二叉树的编号1~n**一一对应**
- 叶子只出现在**最后两层**
- 任一结点若有右孩子则必有左孩子

```
        ①
      ┌─┴─┐
      ②   ③
    ┌┴┐  
    ④ ⑤  
  （这是完全二叉树 ✓）
```
```
        ①
      ┌─┴─┐
      ②   ③
        ┌┴┐
        ④ ⑤
  （4号位应在3的左孩子却空了 → ❌ 不是完全二叉树）
```

### 2.4 二叉树的存储结构

**① 顺序存储结构（数组）**
```
按完全二叉树编号存入数组
适用于：满二叉树、完全二叉树（空间利用率高）
不适用于：普通二叉树（大量空间浪费）

🌰 完全二叉树：
        ①
       ┌┴┐
       ② ③
      ┌┴┐
     ④ ⑤
  → 数组：[-,①,②,③,④,⑤]  ← 1-based索引
```

**② 二叉链表（最常用）**
```c
typedef struct BiTNode {
    TElemType data;
    struct BiTNode *lchild, *rchild;  // 左右孩子指针
} BiTNode, *BiTree;
```
- n个结点的二叉链表中，有 **n+1个空指针域**
  - 分析：n个结点有2n个指针域，用掉n-1个（根无双亲），剩余 n+1 个为空

**③ 三叉链表（带双亲指针）**
```c
typedef struct TrTNode {
    TElemType data;
    struct TrTNode *lchild, *rchild, *parent;  // 多了parent指针
} TrTNode, *TrTree;
```

---

## 3️⃣ 二叉树的遍历 ⭐⭐⭐

### 3.1 四种遍历方式

| 遍历方式 | 顺序 | 口诀 | 用途 |
|:---------|:-----|:------|:-----|
| **前序(PreOrder)** | **根**→左→右 | 根左右 | 表达式求值 |
| **中序(InOrder)** | 左→**根**→右 | 左根右 | BST排序输出 |
| **后序(PostOrder)** | 左→右→**根** | 左右根 | 删除树、表达式求值 |
| **层序(LevelOrder)** | 逐层从左到右 | 逐层 | BFS、求宽度 |

**🌰 示例：**
```
        A
     ┌─┴─┐
     B   C
   ┌─┴┐  ┌┴┐
   D  E  F G

前序：A B D E C F G    (根→左→右)
中序：D B E A F C G    (左→根→右)
后序：D E B F G C A    (左→右→根)
层序：A B C D E F G    (逐层从左到右)
```

### 3.2 递归遍历算法

```c
// 前序遍历  D L R
void PreOrder(BiTree T) {
    if(T) {
        visit(T->data);        // D:访问根结点
        PreOrder(T->lchild);   // L:遍历左子树
        PreOrder(T->rchild);   // R:遍历右子树
    }
}

// 中序遍历  L D R
void InOrder(BiTree T) {
    if(T) {
        InOrder(T->lchild);    // L:遍历左子树
        visit(T->data);        // D:访问根结点
        InOrder(T->rchild);    // R:遍历右子树
    }
}

// 后序遍历  L R D
void PostOrder(BiTree T) {
    if(T) {
        PostOrder(T->lchild);  // L:遍历左子树
        PostOrder(T->rchild);  // R:遍历右子树
        visit(T->data);        // D:访问根结点
    }
}
```

> 💡 **递归遍历的结构规律：** 三句代码顺序不同而已！

### 3.3 非递归遍历（栈实现）⭐⭐

**中序非递归（经典，考试重点！）：**
```
思路：
① 从根开始，一路向左走，沿途结点入栈
② 直到无左孩子 → 出栈访问
③ 然后转向右孩子，重复①②

核心：入栈走左，出栈访问走右
```

```c
void InOrder_NonRecur(BiTree T) {
    SqStack S; InitStack(S);
    BiTree p = T;
    while(p || !StackEmpty(S)) {
        if(p) {
            Push(S, p);           // ① 入栈
            p = p->lchild;        // 向左走
        } else {
            Pop(S, p);            // ② 出栈
            visit(p->data);       // 访问根
            p = p->rchild;        // 向右走
        }
    }
}
```

**🌰 中序非递归模拟：**
```
二叉树：
        A
      ┌┴┐
     B   C

步骤：
① p=A → Push(A), p=B             栈: [A]
② p=B → Push(B), p=NULL          栈: [A,B]
③ p=NULL → Pop→B(输出B), p=NULL  栈: [A]     ← 出栈访问
④ p=NULL → Pop→A(输出A), p=C     栈: []
⑤ p=C → Push(C), p=NULL          栈: [C]
⑥ p=NULL → Pop→C(输出C)          栈: []

输出：B A C ✅
```

**前序非递归（入栈时访问）：**
```c
void PreOrder_NonRecur(BiTree T) {
    SqStack S; InitStack(S);
    BiTree p = T;
    while(p || !StackEmpty(S)) {
        if(p) {
            visit(p->data);       // 入栈时访问 ⭐与中序的区别
            Push(S, p);
            p = p->lchild;
        } else {
            Pop(S, p);
            p = p->rchild;
        }
    }
}
```

**前序 vs 中序非递归对比：**
| 对比 | 前序 | 中序 |
|:-----|:-----|:------|
| 访问时机 | **入栈时**访问 | **出栈时**访问 |
| 访问顺序 | 根→左→右 | 左→根→右 |

### 3.4 层序遍历（队列实现）

```
思路：
① 根结点入队
② 出队一个结点，访问它
③ 将其左孩子、右孩子依次入队
④ 重复②③直到队列为空
```

```c
void LevelOrder(BiTree T) {
    SqQueue Q; InitQueue(Q);
    BiTree p;
    if(!T) return;
    EnQueue(Q, T);
    while(!QueueEmpty(Q)) {
        DeQueue(Q, p);
        visit(p->data);
        if(p->lchild) EnQueue(Q, p->lchild);
        if(p->rchild) EnQueue(Q, p->rchild);
    }
}
```

### 3.5 由遍历序列确定二叉树 ⭐⭐

**已知前序+中序 → 唯一确定二叉树**

```
方法：
① 前序序列的第一个结点 = 根
② 在中序序列中找到根的位置 → 左边是左子树，右边是右子树
③ 递归处理左右子树

🌰 前序：ABCDEFG  中序：CBEDAFG
  前序第一个=A = 根
  中序：C B E D | A | F G
                 根
  左子树中序：C B E D
  右子树中序：F G
  
  左子树前序：B C D E (对应前序中除去A后的前4个)
  左子树在中序：C B E D
  → B是左子树根
  → 中序中B左边C，右边E D
  → 递归...

结果二叉树：
      A
    ┌┴┐
   B   F
  ┌┴┐  └┐
  C  D   G
     └┐
      E
```

**已知后序+中序 → 唯一确定二叉树**
```
方法类似：后序最后一个 = 根
```

---

## 4️⃣ 线索二叉树 ⭐⭐

### 4.1 为什么需要线索化？

在n个结点的二叉链表中，有**n+1个空指针域**。利用这些空指针域，指向遍历序列中的**前驱**和**后继**，方便遍历。

### 4.2 定义

- **前驱/后继：** 在二叉树的某遍历序列中两个相邻的结点互称为前驱/后继
- **线索：** 指向前驱或后继的指针
- **线索二叉树：** 加上线索的二叉链表表示的二叉树
- **线索化：** 对二叉树按某种遍历次序使其变为线索二叉树的过程

### 4.3 实现方式

在结点中增加两个标志域：
```
lt (LTag) : 0 → lchild指向左孩子；1 → lchild指向前驱
rt (RTag) : 0 → rchild指向右孩子；1 → rchild指向后继
```

```c
typedef enum PointerTag { Link, Thread };  // Link=0指针, Thread=1线索

typedef struct BiThrNode {
    TElemType data;
    PointerTag LTag, RTag;
    struct BiThrNode *lchild, *rchild;
} BiThrNode, *BiThrTree;
```

### 4.4 中序线索化示例

```
原始树：     A
          ┌┴┐
         B   C
       ┌┴┐
      D   E

中序序列：D B E A C

线索化后：
  D → lchild=NULL(Thread指向前驱NULL), rchild指向B(后继)
  B → lchild指向D(前驱), rchild指向E(后继)
  E → lchild指向B(前驱), rchild指向A(后继)
  A → lchild指向E(前驱), *原rchild指向C*
  C → lchild指向A(前驱), rchild=NULL(Thread)
```

### 4.5 中序线索化算法

```c
Status InorderThreading(BiThrTree &Thrt, BiThrTree T) {
    // 中序遍历二叉树T，并将其线索化，Thrt指向头结点
    if(!(Thrt = (BiThrTree)malloc(sizeof(BiThrNode)))) exit(OVERFLOW);
    Thrt->LTag = Link; Thrt->RTag = Thread;  // 建头结点
    Thrt->rchild = Thrt;                     // 右指针回指
    if(!T) Thrt->lchild = Thrt;              // 空树，左指针回指
    else {
        Thrt->lchild = T;
        BiThrNode *pre = Thrt;
        InThreading(T, pre);                 // 中序遍历进行线索化
        pre->rchild = Thrt;                  // 最后一个结点线索化
        pre->RTag = Thread;
        Thrt->rchild = pre;
    }
    return OK;
}

void InThreading(BiThrTree p, BiThrTree &pre) {
    if(p) {
        InThreading(p->lchild, pre);         // 左子树线索化
        if(!p->lchild) {                     // 前驱线索
            p->LTag = Thread;
            p->lchild = pre;
        }
        if(!pre->rchild) {                   // 后继线索
            pre->RTag = Thread;
            pre->rchild = p;
        }
        pre = p;                             // 保持pre指向p的前驱
        InThreading(p->rchild, pre);         // 右子树线索化
    }
}
```

### 4.6 遍历中序线索二叉树

```
找结点后继的方法：
  (1) 若 rt=1 → rchild直接指向后继
  (2) 若 rt=0 → 后继 = 右子树的"最左下"结点（左链尾lt=1的结点）

找结点前驱的方法：
  (1) 若 lt=1 → lchild直接指向前驱
  (2) 若 lt=0 → 前驱 = 左子树的"最右下"结点（右链尾rt=1的结点）
```

---

## 5️⃣ 树的存储结构

### 5.1 双亲表示法

**思路：** 每个结点保存其双亲在数组中的下标

```c
#define MAX_TREE_SIZE 100
typedef struct PTNode {
    TElemType data;
    int parent;           // 双亲位置域
} PTNode;
typedef struct {
    PTNode nodes[MAX_TREE_SIZE];
    int r, n;             // 根的位置和结点数
} PTree;
```

**特点：** 找双亲容易(O(1))，找孩子难(O(n))

```
🌰 树：
        A
     ┌──┼──┐
     B  C  D
   ┌─┴┐    └┐
   E  F      G

数组表示：
  index  data  parent
    0     A      -1  (根)
    1     B       0
    2     C       0
    3     D       0
    4     E       1
    5     F       1
    6     G       3
```

### 5.2 孩子表示法

**思路：** 每个结点用单链表链接其所有孩子

```c
typedef struct CTNode {      // 孩子结点
    int child;
    struct CTNode *next;
} *ChildPtr;

typedef struct {
    TElemType data;
    ChildPtr firstchild;     // 孩子链表头指针
} CTBox;

typedef struct {
    CTBox nodes[MAX_TREE_SIZE];
    int n, r;
} CTree;
```

**特点：** 找孩子容易，找双亲难

**改进：带双亲的孩子链表** = 在孩子表示法中加上parent域 → 双向查找

### 5.3 孩子兄弟表示法（二叉链表表示树）

```c
typedef struct CSNode {
    ElemType data;
    struct CSNode *firstchild, *nextsibling;  // 第一个孩子，下一个兄弟
} CSNode, *CSTree;
```

**特点：**
- 用二叉链表存储树
- firstchild指向第一个孩子
- nextsibling指向下一个兄弟
- 操作容易，但破坏了树的层次感

```
🌰 树：
     A
   ┌─┼─┐
   B C D
  ┌┴┐  └┐
  E F   G

孩子兄弟表示法：
  A → firstchild=B, nextsibling=NULL
  B → firstchild=E, nextsibling=C
  C → firstchild=NULL, nextsibling=D
  D → firstchild=G, nextsibling=NULL
  E → firstchild=NULL, nextsibling=F
  F → firstchild=NULL, nextsibling=NULL
  G → firstchild=NULL, nextsibling=NULL
```

---

## 6️⃣ 树与二叉树的转换 ⭐

### 6.1 树 → 二叉树

**三步：加线、抹线、旋转**

```
① 加线：在兄弟之间加一连线
② 抹线：对每个结点，除了左孩子外，去除与其他孩子之间的连线
③ 旋转：以树根为轴，顺时针旋转45°

🌰：
     A               A               A
   ┌─┼─┐           ┌─┼─┐           ┌┴┐
   B C D    →加线→  B-C-D   →抹线→  B  C
  ┌┴┐              ┌┴┐            ┌┴┐  └┐
  E F              E F            E  F  D
                                  ┌┴┐   └┐
                                  E  F   G
特点：树转换成的二叉树其右子树一定为空！
```

### 6.2 二叉树 → 树

**三步：加线、抹线、调整**
```
① 加线：若p是双亲的左孩子，将p的右孩子、右孩子的右孩子...与p的双亲相连
② 抹线：抹掉二叉树中所有右孩子连线
③ 调整：按层次排列
```

### 6.3 森林 → 二叉树

```
① 将森林中各棵树分别转换成二叉树
② 将每棵树的根结点用线相连
③ 以第一棵树根为二叉树的根，顺时针旋转
```

### 6.4 二叉树 → 森林

```
① 抹线：将根结点与右孩子连线，及沿右分支找到的所有右孩子间连线抹掉
② 还原：将每个孤立的二叉树还原为树
```

---

## 7️⃣ 树的遍历

| 遍历方式 | 顺序 |
|:---------|:------|
| **先根遍历** | 访问根 → 依次先根遍历每棵子树 |
| **后根遍历** | 依次后根遍历每棵子树 → 访问根 |
| **层次遍历** | 从第一层开始，逐层从左到右 |

```
🌰 树：
        A
     ┌──┼──┐
     B  C  D
    ┌┴┐  ┌┴┐
    E  F G  H
  ┌┐
  I J

先根遍历：A B E I J F C G D H
后根遍历：I J E F B C G H D A
层次遍历：A B C D E F G H I J
```

---

## 8️⃣ Huffman树（最优二叉树）⭐⭐⭐

### 8.1 基本概念

| 术语 | 含义 |
|:-----|:------|
| **路径** | 树中一个结点到另一个结点的分支 |
| **路径长度** | 路径上的分支数 |
| **树的路径长度** | 从根到每个结点的路径长度之和 |
| **带权路径长度(WPL)** | 所有叶子结点的(权值×路径长度)之和 |
| **Huffman树** | WPL最小的二叉树 = 最优二叉树 |

### 8.2 WPL计算示例

```
有4个叶子结点，权值分别为7,5,2,4

  ①           ②             ③
    7          7             2
   ┌┴┐       ┌┴┐          ┌┴┐
   5  2       5  4         4  7
     ┌┴┐   ┌┐                ┌┴┐
     4  B   2 4               5  B
   WPL=     WPL=            WPL=
   7×2     7×3              7×1
   +5×2     +5×3            +5×2
   +2×2     +2×1            +2×3
   +4×2     +4×2            +4×3
   =36      =46             =35  ← 最小！

③的WPL=7×1+5×2+2×3+4×3=35 ✅ 是Huffman树
```

### 8.3 Huffman算法（构造步骤）⭐⭐

```
① 根据n个权值 {w₁,w₂,...,wₙ}，构造n棵只有根结点的二叉树
② 从森林中选两棵根结点权值最小的树作左右子树，构造新二叉树
   新根权值 = 左子树根权值 + 右子树根权值
③ 在森林中删除这两棵树，加入新树
④ 重复②③，直到只剩一棵树 → 就是Huffman树
```

**🌰 完整示例：w = {5, 29, 7, 8, 14, 23, 3, 11}**
```
第1步：选出最小的3和5 → 合并为8
第2步：选出7和8(新) → 合并为15
第3步：选出8(原)和11 → 合并为19
第4步：选出14和15 → 合并为29
第5步：选出19和23 → 合并为42
第6步：选出29和29 → 合并为58
第7步：选出42和58 → 合并为100

             100
        ┌─────┴─────┐
       42           58
    ┌──┴──┐      ┌──┴──┐
   19     23    29     29
  ┌┴┐          ┌┴┐    ┌┴┐
  8 11        14 15   5  (29)
┌┴┐           ┌┴┐
3 5           7 8
              ┌┴┐
              3 5
```

### 8.4 Huffman编码 ⭐⭐

**思想：** 根据字符出现频率构造Huffman树→频率高的字符编码短→总长最小

**编码规则：**
- 左分支标"0"，右分支标"1"
- 从根到叶子的路径上0/1序列 = 该字符的编码

```
🌰 D = {C, A, S, T, ;}  频率 w = {2, 4, 2, 3, 3}

构建Huffman树：
         14
      ┌──┴──┐
      6     8
    ┌┴┐   ┌┴┐
    A  T  ;  (4)
   (4)(3) (3)┌┴┐
             C S
            (2)(2)

左0右1，得到编码：
  T:   00
  ;:   01
  A:   10
  C:   110
  S:   111

电文 "CAS" → 110 10 111
```

**Huffman解码：**
```
从根开始，按电文逐位取码：
  0→左走，1→右走
  到达叶子 → 译出一个字符
  再回根继续

🌰 电文 "1101000" → 从Huffman树根开始：
  110 → C(到叶子)
  10  → A
  00  → T
  译文："CAT"
```

### 8.5 Huffman算法实现

```c
typedef struct {
    unsigned int weight;
    unsigned int parent, lchild, rchild;
} HTNode, *HuffmanTree;  // 动态分配数组存储

// n个叶子结点的Huffman树有2n-1个结点
void HuffmanCoding(HuffmanTree &HT, HuffmanCode &HC, int *w, int n) {
    if(n <= 1) return;
    int m = 2 * n - 1;
    HT = (HuffmanTree)malloc((m+1) * sizeof(HTNode));  // 0号未用
    // 初始化n个叶子结点
    for(int i=1; i<=n; i++) {
        HT[i].weight = w[i-1];
        HT[i].parent = HT[i].lchild = HT[i].rchild = 0;
    }
    // 初始化内部结点
    for(int i=n+1; i<=m; i++)
        HT[i].parent = HT[i].lchild = HT[i].rchild = 0;

    // 构建Huffman树
    for(int i=n+1; i<=m; i++) {
        // 在HT[1..i-1]选parent=0且weight最小的两个结点s1,s2
        Select(HT, i-1, s1, s2);
        HT[s1].parent = i; HT[s2].parent = i;
        HT[i].lchild = s1; HT[i].rchild = s2;
        HT[i].weight = HT[s1].weight + HT[s2].weight;
    }

    // 从叶子到根逆向求每个字符的Huffman编码
    HC = (HuffmanCode)malloc((n+1) * sizeof(char*));
    char *cd = (char*)malloc(n * sizeof(char));
    cd[n-1] = '\0';
    for(int i=1; i<=n; i++) {
        int start = n-1;
        for(int c=i, f=HT[i].parent; f!=0; c=f, f=HT[f].parent) {
            if(HT[f].lchild == c) cd[--start] = '0';
            else cd[--start] = '1';
        }
        HC[i] = (char*)malloc((n-start) * sizeof(char));
        strcpy(HC[i], &cd[start]);
    }
    free(cd);
}
```

---

## 9️⃣ 二叉排序树（BST）⭐⭐

### 9.1 定义

二叉排序树或是一棵空树，或是具有以下性质的二叉树：
- 左子树所有结点的值 **<** 根结点的值
- 右子树所有结点的值 **≥** 根结点的值
- 左右子树也分别是二叉排序树

> **中序遍历BST → 递增有序序列！**

### 9.2 查找算法

```c
// 递归查找
BiTree SearchBST(BiTree T, KeyType key) {
    if(!T || EQ(key, T->data.key)) return T;
    if LT(key, T->data.key) return SearchBST(T->lchild, key);
    else return SearchBST(T->rchild, key);
}

// 查找插入位置（用于插入）
void SearchBST(BiTree T, KeyType key, BiTree f, BiTree &p) {
    // p指向查找路径上访问的最后一个结点
    if(!T) { p = f; return; }
    if LT(key, T->data.key) SearchBST(T->lchild, key, T, p);
    else SearchBST(T->rchild, key, T, p);
}
```

### 9.3 插入算法

```c
void InsertBST(BiTree &T, ElemType e) {
    BiTree p;
    SearchBST(T, e.key, NULL, p);
    BiTree s = (BiTree)malloc(sizeof(BiTNode));
    s->data = e; s->lchild = s->rchild = NULL;
    if(!p) T = s;                              // 新根
    else if LT(e.key, p->data.key) p->lchild = s;  // 左孩子
    else p->rchild = s;                        // 右孩子
}
```

**🌰 从空树开始插入序列 {10, 18, 3, 8, 12, 2, 7, 3}：**
```
10 →      10
18 →      10
            └┐
             18
3 →      10
        ┌┴┐
       3  18
8 →     10
       ┌┴┐
      3  18
      └┐
       8
...继续...
最终BST：
        10
      ┌──┴──┐
      3     18
    ┌─┴┐   ┌┴┐
    2  8   12  ...
      ┌┴┐
      7  ...

中序遍历：2 3 7 8 10 12 18 ... → 有序序列 ✅
```

### 9.4 删除算法 ⭐⭐

三种情况：

**情况①：p为叶子结点**
```
直接删除，修改双亲f的指针为NULL
f->lchild = NULL 或 f->rchild = NULL
```

**情况②：p只有左子树或只有右子树**
```
p只有左子树 → p的左孩子代替p
p只有右子树 → p的右孩子代替p
```

**情况③：p左右子树均非空（最复杂）**
```
方法：找p的左子树中的最大结点（即左子树最右边的结点）s
      用s的值替换p的值
      删除s（s一定是叶子或只有左子树）

等价描述：p的前驱（中序序列中p的前一个结点）替换p
```

```c
Status DeleteBST(BiTree &T, KeyType key) {
    if(!T) return FALSE;
    else {
        if(EQ(key, T->data.key)) return Delete(T);
        else if(LT(key, T->data.key)) return DeleteBST(T->lchild, key);
        else return DeleteBST(T->rchild, key);
    }
}

Status Delete(BiTree &p) {
    if(!p->rchild) {           // 右子树空→重接左子树
        BiTree q = p; p = p->lchild; free(q);
    } else if(!p->lchild) {    // 左子树空→重接右子树
        BiTree q = p; p = p->rchild; free(q);
    } else {                   // 左右子树均非空
        BiTree q = p, s = p->lchild;
        while(s->rchild) { q = s; s = s->rchild; }  // 找左子树的最右结点
        p->data = s->data;                           // s替换p
        if(q != p) q->rchild = s->lchild;            // 重接q的右子树
        else q->lchild = s->lchild;                  // 重接q的左子树
        free(s);
    }
    return TRUE;
}
```

---

## ✏️ 【作业】

### 作业1：由遍历序列确定二叉树

请分别画出以下三种情况对应的二叉树：

**(1)** 前序序列：EBADCFHGIKJ &emsp; 中序序列：ABCDEFGHIJK

<div class="q-ans">

**解法：前序找根，中序分左右**
```
前序第一个=E → 根=E
中序：A B C D | E | F G H I J K
               根
左子树：前序B A D C, 中序A B C D
右子树：前序F H G I K J, 中序F G H I J K

继续递归...
最终二叉树：
       E
     ┌─┴──┐
     B    F
   ┌─┴┐   └┐
   A  D    H
     ┌┴   ┌┴┐
     C    G I
            └┐
             K
             └┐
              J
```
</div>

**(2)** 中序序列：DCBGEAHFIJK &emsp; 后序序列：DCEGBFHKJIA

<div class="q-ans">

**解法：后序最后一个=根**
```
后序最后一个=A → 根=A
中序：D C B G E | A | H F I J K
               根
左右子树分别用后序中对应部分递归...
```
</div>

**(3)** 层序序列：ABCDEFGHIJ &emsp; 中序序列：DBGEHJACIF

<div class="q-ans">

**解法：层序第一个=根**
```
层序第一个=A → 根=A
中序：D B G E H J | A | C I F
                 根
```
</div>

### 作业2：先序非递归遍历

试利用栈的基本操作写出先序遍历的非递归算法：

<div class="q-ans">

```c
Status POTraverse(BiTree &T, Status (*Visit)(TElemType e)) {
    BiTree p;
    Stack s;
    InitStack(s);
    p = T;
    while(p || !StackEmpty(s)) {
        if(p) {
            if(!Visit(p->data)) return ERROR;  // 访问根
            Push(s, p->rchild);                // 右子树入栈
            p = p->lchild;                     // 继续遍历左子树
        } else {
            Pop(s, p);                         // 退栈
        }
    }
    return OK;
}
```

**前序非递归 vs 中序非递归：**
| 对比 | 前序非递归 | 中序非递归 |
|:-----|:-----------|:-----------|
| 访问时机 | 入栈**前**访问 | 出栈**后**访问 |
| 栈中存什么 | 右孩子指针 | 当前结点 |
</div>

### 作业3：递归算法

**(1)** 在二叉树中求位于先序序列中第k个位置的结点的值：

<div class="q-ans">

```c
Status PONodeK(TElemType &e, int &i, int k, BiTree &T) {
    if(T) {
        i++;
        if(i == k) e = T->data;               // 找到第k个
        else {
            PONodeK(e, i, k, T->lchild);      // 左子树找
            PONodeK(e, i, k, T->rchild);      // 右子树找
        }
    }
    return OK;
}
```
</div>

**(2)** 计算二叉树中叶子结点的数目：

<div class="q-ans">

```c
Status POLeafNodeNum(int &i, BiTree &T) {
    if(T) {
        if(!T->lchild && !T->rchild) i++;     // 叶子计数
        POLeafNodeNum(i, T->lchild);           // 左子树
        POLeafNodeNum(i, T->rchild);           // 右子树
    }
    return OK;
}
```
</div>

### 作业4：线索二叉树判定

判断下列线索二叉链表的遍历类型，画出该线索二叉树的形态，并给出对应的遍历序列：

<div class="q-ans">

**答案：** 为**先序线索二叉链表**。根据结点的LTag/RTag标志和指针指向可判定为前序线索化，对应的遍历序列即为前序序列。
</div>

## 🧠 本章口诀

```
树是一对多的层次结构，二叉树子树有左右之分

五个性质要熟记：
  第i层最多2^(i-1)，深度k最多2^k-1
  叶子n₀=n₂+1，完全二叉树深度⌊log₂n⌋+1
  完全二叉树编号：双亲⌊i/2⌋左孩2i右孩2i+1

二叉树遍历四种：前中后序和层序
前序根左右，中序左根右，后序左右根
递归三句半，非递归用栈
中序：入栈走左，出栈访问走右
层序：队列逐层遍历

线索二叉树利用空指针指前驱后继
中序线索化：左子线索化→当前线索化→右子线索化

Huffman树：权值小在深层，权值大在浅层，WPL最小
左0右1编码，频率高编码短

二叉排序树：左小右大
中序遍历BST → 有序序列
删除分三种：叶子直接删，单子用子替，双子找前驱替
```

<div class="q-ans">

**📝 遍历对比总结：**
| 遍历方式 | 顺序 | 栈/队列 | 访问时机 | 用途 |
|:---------|:-----|:---------|:---------|:-----|
| 前序 | DLR | 栈 | 入栈时 | 表达式求值 |
| 中序 | LDR | 栈 | 出栈时 | BST排序 |
| 后序 | LRD | 栈 | 两次入栈/标志 | 删除树 |
| 层序 | 逐层 | 队列 | 出队时 | BFS |

</div>
