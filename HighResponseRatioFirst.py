# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

"""
创建一个大字典，大字典的键为数字，作为最后的输出顺序。而键所对应的值是字典类型的。用于储存作业的各个数据。
首先数据的初始化都默认是第一个作业被执行所生成的数据（方便找到第一个作业后可以直接跳过修改阶段）。
当作业名为Z时，作业的创建结束。
"""


# 创建进程
def Creat():
    Dic = {}
    Index = 0
    while True:
        Name = input("请输入进程名(输入Z结束)：")
        if Name == "Z":
            return Dic
        EnterTime = eval(input("请输入进入时间："))
        RunTime = eval(input("请输入运行时间："))
        Values = {
            Index: {
                "作业名": Name,
                "进入时间": EnterTime,
                "运行时间": RunTime,
                "开始时间": EnterTime,
                "完成时间": EnterTime + RunTime,
                "周转时间": RunTime,
                "带权周转时间": 1,
            }
        }
        Dic.update(Values)
        Index += 1


"""
以进入时间为对象，使用冒泡排序对作业进行排序。索引越小对应的键里的进入时间越早，即作业被创建的越早，索引值越小。
"""


# 第一次排序
def FirstSort(Data):
    for Index in range(len(Data)):
        Min = Data[Index]
        Count = Index
        for InnerIndex in range(Index, len(Data)):
            if Min["进入时间"] > Data[InnerIndex]["进入时间"]:
                Min = Data[InnerIndex]
                Count = InnerIndex
        Temp = Data[Index]
        Data[Index] = Min
        Data[Count] = Temp


"""
少了这步就可能出现BUG(即还没创建就开始执行)。所以这一步就是在进行筛选，找出符合条件的作业。
"""


# 找出在作业结束前被创建的作业
def SelectEnterTime(Data, Finish, Index):
    Dic = {}
    for InnerIndex in range(Index, len(Data)):
        if Finish >= Data[InnerIndex]["进入时间"]:
            Ans = {InnerIndex: Data[InnerIndex]}
            Dic.update(Ans)
    return Dic


"""
在符合条件的作业下，找出响应比最大的作业的索引，因为在主函数中需要进行小字典（即作业）的交换。
"""


# 找出响应比最大的作业相对应的索引
def Response(Filter, Finish, Index):
    MAX = (Finish - Filter[Index]["进入时间"] + Filter[Index]["运行时间"]) / Filter[Index]["运行时间"]
    MaxCount = Index
    for InnerIndex in range(Index, len(Filter)):
        Wait = Finish - Filter[InnerIndex]["进入时间"]
        ResponseTime = (Wait + Filter[InnerIndex]["运行时间"]) / Filter[InnerIndex]["运行时间"]
        if ResponseTime > MAX:
            MAX = ResponseTime
            MaxCount = InnerIndex
    return MaxCount


"""
修改开始时间、完成时间、周转时间、带权周转时间。
"""


# 修改数据
def Write(Data, Finish, Index):
    Data[Index]["开始时间"] = Finish
    Data[Index]["完成时间"] = Finish + Data[Index]["运行时间"]
    Data[Index]["周转时间"] = Data[Index]["完成时间"] - Data[Index]["进入时间"]
    Data[Index]["带权周转时间"] = Data[Index]["周转时间"] / Data[Index]["运行时间"]


"""
打印输出数据
"""


# 打印输出
def PPrint(Data):
    SZ, SD = 0, 0
    for Index in range(len(Data)):
        print(Data[Index])
        SZ += Data[Index]["周转时间"]
        SD += Data[Index]["带权周转时间"]
    print("平均周转时间{0:.2f},平均带权周转时间{1:.2f}".format(SZ / len(Data), SD / len(Data)))


def Main():
    Data = Creat()
    FirstSort(Data)
    Finish = Data[0]["完成时间"]
    for Index in range(1, len(Data)):
        Filter = SelectEnterTime(Data, Finish, Index)
        if Filter == {}:
            break
        Index = Response(Filter, Finish, Index)
        Temp = Data[Index]
        Data[Index] = Filter[Index]
        Filter[Index] = Temp
        Write(Data, Finish, Index)
        Finish = Data[Index]["完成时间"]
    PPrint(Data)


if __name__ == "__main__":
    Main()
