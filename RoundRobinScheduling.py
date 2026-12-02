# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

import random


def CreateP(Randnum):
    """
    创建字典，根据输入的进程数进行创建进程字典，时间为随机1-9s之间
    """
    PDictionary = {}
    # 获取一个a-z的列表
    AlphabetList = list(map(chr, range(ord("a"), ord("z") + 1)))

    for Index in range(0, Randnum):
        # 默认进程名为a-z顺序排序
        PDictionary[AlphabetList[Index]] = random.randint(1, 9)
    return PDictionary


def LunzhuanP(PDictionary, Randnum):
    """
    开始轮转
    """
    print("进程名称" + " " + "每个进程需要工作的时间")
    PTime = {}
    PList = [[-1 for Index in range(4)] for InnerIndex in range(Randnum + 1)]
    # 添加输出头
    PList[0][0] = "Name"
    PList[0][1] = "run"
    PList[0][2] = "req"
    PList[0][3] = "status"
    ZValue = 1
    for Name, Time in PDictionary.items():
        # 将进程初始化设置初始值
        PList[ZValue][0] = Name
        PList[ZValue][1] = 0
        PList[ZValue][2] = Time
        PList[ZValue][3] = "R"
        PTime[Name] = 0
        ZValue += 1

    # 将随机生产的进程名和所需时间打印出来
    for Name, Time in PDictionary.items():
        print("\t" + Name + "\t\t\t", Time)

    # 判断条件
    InnerIndex = 1
    # 代表CPU时刻
    Time = 1
    while True:
        if len(PList) == 1:
            print("进程执行完毕")
            for Name, Time in PTime.items():
                print("进程%s的执行周期为:%s" % (Name, Time))
            break

        # 判断是否有进程执行完毕
        for YValue in range(1, len(PList) - 1):
            if PList[YValue][3] == "E":
                del PList[YValue]

        # 轮转到，进行加1操作
        if len(PList) - 1 >= InnerIndex:
            if PList[InnerIndex][1] + 1 <= PList[InnerIndex][2]:
                PList[InnerIndex][1] += 1
                if PList[InnerIndex][1] == PList[InnerIndex][2]:
                    PList[InnerIndex][3] = "E"
            else:
                del PList[InnerIndex]
                continue
        else:
            InnerIndex = InnerIndex - len(PList) + 1
            continue

        print("cpu时刻:", Time)
        print("正在执行的进程:", PList[InnerIndex][0])
        # 对应进程名的操作进行+1，代表运行了1个周期
        PTime[PList[InnerIndex][0]] += 1
        InnerIndex += 1
        Time += 1
        for Index in range(len(PList)):
            print(PList[Index])


def Main():
    while True:
        Randnum = input("请输入进程数:")
        if Randnum.isdigit():
            Randnum = int(Randnum)
            PDictionary = CreateP(Randnum)
            LunzhuanP(PDictionary, Randnum)

        else:
            print("输入的不是有效数字")


if __name__ == "__main__":
    Main()
