# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/


class Page:
    def __init__(self, Number, Time):
        # 记录页面号
        self.num = Number
        # 记录调入内存时间
        self.time = Time


class Main:
    # 初始化内存单元，缓冲区
    def __init__(self, M=4, N=20, FirstValue=None):
        # 以上设定了默认值
        if FirstValue is None:
            FirstValue = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
        self.queue = []  # 记录调入队列
        self.k = -1  # 每载入一次加一 即缺页次数
        self.flag = -1  # 标记内存4个空
        self.a = FirstValue  # 需要排序的页面列表
        self.M = M  # 缓冲区的大小
        self.N = N  # 需要排序的页面列表的长度
        # 初始化内存单元
        self.b = [Page(-1, self.M - Index - 1) for Index in range(0, self.M)]
        # 初始化内存当前状态，缓冲区 初始化页号全为-1
        self.c = [[-1 for Index in range(0, self.N)] for InnerIndex in range(0, self.M)]
        self.Process()

    # 打印图表用
    def PrintString(self):
        SeparatorText = "---+"
        print("|", end="")
        for _Index in range(0, self.N - 1):
            print(SeparatorText, end="")
        print("---|")

    # 取得在内存中停留最久的页面，默认状态下为最早点入的页面
    def GetMax(self, SecondValue):
        MaximumTime = -1
        Flag = 0
        for Index in range(0, self.M):
            if SecondValue[Index].time > MaximumTime:
                MaximumTime = SecondValue[Index].time
                Flag = Index
        return Flag

    # 判断页面是否已在内存中（fold为需要判断的页面）
    def Equation(self, Fold, SecondValue):
        for Index in range(0, self.M):
            if Fold == SecondValue[Index].num:
                return Index  # 返回页面序号
        return -1

    # LRU 算法
    def Lru(self, Fold):
        Value = self.Equation(Fold, self.b)
        if Value >= 0:
            self.b[Value].time = 0  # 如果已经存在则刷该页面新时间
            for Index in range(0, self.M):
                if Index != Value:  # 其余页面时间加一
                    self.b[Index].time += 1
        else:
            self.queue.append(Fold)
            self.k += 1  # 新页调入就得加一
            Value = self.GetMax(self.b)  # 找到最旧的页面
            self.b[Value].num = Fold  # 替换该页面
            self.b[Value].time = 0
            for Index in range(0, self.M):
                if Index != Value:  # 其余页面时间加一
                    self.b[Index].time += 1

    # OPT 算法
    def Opt(self, Fold, Index):
        # index记录当前页序号
        MaximumTime = -1
        Value = self.Equation(Fold, self.b)
        if Value >= 0:
            pass
        else:
            self.queue.append(Fold)
            self.k += 1

            for Index in range(0, self.M):
                for InnerIndex in range(Index + 1, self.N):
                    if self.b[Index].num == self.a[InnerIndex]:
                        # 这里的时间指的是距离下次使用的时间
                        self.b[Index].time = InnerIndex - Index
                        break
                    else:  # 不会再用到的设置非常大的时间
                        self.b[Index].time = 999

            for Index in range(0, self.M):
                if self.b[Index].num == -1:  # 如果有空位
                    Value = Index
                    break
                else:
                    if self.b[Index].time > MaximumTime:  # 找到缓冲区时间最长的
                        MaximumTime = self.b[Index].time
                        Value = Index
            self.b[Value].num = Fold

    def Reset(self):  # 重置内存区、队列等，便于更换算法
        self.b = [Page(-1, self.M - Index - 1) for Index in range(0, self.M)]
        self.c = [[-1 for Index in range(0, self.N)] for InnerIndex in range(0, self.M)]
        self.queue = []
        self.k = -1

    # 打印内存状态
    def Myprint(self):
        self.PrintString()
        for Index in range(0, self.N):  # 打印第一行 即要求存入的页面序列
            print("|%2d" % (self.a[Index]), end=" ")  # 两位整数，空格结尾
        print("|")

        self.PrintString()
        for Index in range(0, self.M):
            for InnerIndex in range(0, self.N):
                if self.c[Index][InnerIndex] == -1:
                    print("|%2c" % (32), end=" ")  # 无页面打印空格
                else:
                    print("|%2d" % (self.c[Index][InnerIndex]), end=" ")
            print("|")

        self.PrintString()
        print("调入队列为")
        for Index in range(0, self.k + 1):
            print("%2d" % (self.queue[Index]), end=" ")
        print("\n缺页次数为：%6d\n缺页率：%16.6f" % (self.k + 1, (float)(self.k + 1) / self.N))

    # 主程序
    def Process(self):
        # lru算法
        self.Reset()
        for Index in range(0, self.N):
            self.Lru(self.a[Index])
            # 记录当前的内存单元中的页面
            for InnerIndex in range(0, self.M):
                self.c[InnerIndex][Index] = self.b[InnerIndex].num
        print("lru算法内存状态为：")
        self.Myprint()

        # opt 算法
        self.Reset()
        for Index in range(0, self.N):
            self.Opt(self.a[Index], Index)
            # 记录当前的内存单元中的页面
            for InnerIndex in range(0, self.M):
                self.c[InnerIndex][Index] = self.b[InnerIndex].num
        print("opt算法内存状态为：")
        self.Myprint()


if __name__ == "__main__":
    FirstValue = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    N = len(FirstValue)
    M = 4  # 可以改为3或其他大小
    Main(M, N, FirstValue)
