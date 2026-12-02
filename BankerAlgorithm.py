# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

"""
设计有n个进程共享m个系统资源的系统，进程可动态的申请和释放资源，系统按各进程的申请动态的分配资源。
系统能显示各个进程申请和释放资源，以及系统动态分配资源的过程，便于用户观察和分析；
要输入3种资源，5个进程
"""

import copy
import numpy as np


class ProcessControlBlock:
    def __init__(self, MiddleValue):
        self.ProcessId = 0
        self.finish = False  # 是否符合安全性，true表示符合安全性，false表示否
        self.Need = np.zeros([MiddleValue], dtype=int)  # 最大需求
        self.Allocation = np.zeros([MiddleValue], dtype=int)  # 已分配资源
        # self.Need = self.Max-self.Allocation          #还需要的资源

    def PrintInitialState(self):  # 显示最初的顺序 max、allocation、need、available
        Max = self.Need + self.Allocation
        if self.ProcessId == 0:
            print(
                ("进程%d" + "\t" + str(Max) + "\t" + "   " + str(self.Allocation) + "\t" + "  " + str(self.Need) + "\t")
                % self.ProcessId,
                end="",
            )
        else:
            print(
                ("进程%d" + "\t" + str(Max) + "\t" + "   " + str(self.Allocation) + "\t" + "  " + str(self.Need))
                % self.ProcessId
            )


def Init(ProcessList, Count, MiddleValue):
    # 采用书本上的P113的银行家算法的例子数据
    for _ in range(Count):
        ProcessList.append(ProcessControlBlock(MiddleValue))
    ProcessList[0].ProcessId = 0
    ProcessList[0].Need = np.array([7, 4, 3], dtype=int)
    ProcessList[0].Allocation = np.array([0, 1, 0], dtype=int)
    ProcessList[1].ProcessId = 1
    ProcessList[1].Need = np.array([1, 2, 2], dtype=int)
    ProcessList[1].Allocation = np.array([2, 0, 0], dtype=int)
    ProcessList[2].ProcessId = 2
    ProcessList[2].Need = np.array([6, 0, 0], dtype=int)
    ProcessList[2].Allocation = np.array([3, 0, 2], dtype=int)
    ProcessList[3].ProcessId = 3
    ProcessList[3].Need = np.array([0, 1, 1], dtype=int)
    ProcessList[3].Allocation = np.array([2, 1, 1], dtype=int)
    ProcessList[4].ProcessId = 4
    ProcessList[4].Need = np.array([4, 3, 1], dtype=int)
    ProcessList[4].Allocation = np.array([0, 0, 2], dtype=int)
    Available = np.array([3, 3, 2], dtype=int)
    # 显示初始化时的数据情况，按照课本那样显示
    print("                 T0时刻进程和资源分配情况")
    print("      " + "\t" + "  Max" + "\t" + "  Allocation" + "\t" + "Need" + "\t" + "Available")
    for Index in range(Count):
        ProcessList[Index].PrintInitialState()
        if Index == 0:
            print(str(Available))


def Compare(FirstValue, SecondValue):  # 1表示a小于等于b，0是a大于b
    FlagAll = 1
    for Index in range(len(FirstValue)):
        if FirstValue[Index] > SecondValue[Index]:
            FlagAll = 0
    return FlagAll


def JudgeFullTrue(ProcessList):  # 判断序列是不是状态都是True，都是1，不都是就是0
    Flag = 1
    for Index in ProcessList:
        if not Index.finish:
            Flag = 0
    return Flag


def IsSafe(ProcessList, Work, ProcessId):  # 安全性判断
    Work1 = copy.deepcopy(Work)
    SafeList = []

    while True:
        Flag = 0
        for Index in range(len(ProcessList)):
            if not ProcessList[Index].finish and Compare(ProcessList[Index].Need, Work) == 1:
                Work += ProcessList[Index].Allocation
                ProcessList[Index].finish = True
                SafeList.append(ProcessList[Index])
                Flag = 1
                continue
        if JudgeFullTrue(ProcessList) == 1:
            if ProcessId == 0:
                print("T0时刻系统安全,安全序列为:", end="")
            else:
                print(("P%d申请资源时系统安全序列为:") % ProcessId, end="")

            # 打印安全序列
            for Index in SafeList:
                print("P" + str(Index.ProcessId), end="  ")

            print("")
            if ProcessId == 0:
                print("             T0时刻进程安全序列")
            else:
                print("             P%d申请资源时的安全检查" % ProcessId)
            print(
                "      "
                + "\t"
                + "  Max"
                + "\t"
                + "    Need"
                + "\t"
                + "Allocation"
                + "\t"
                + " Work+Allocation"
                + "\t"
                + "Finish"
            )
            for Index in SafeList:
                print(
                    "进程"
                    + str(Index.ProcessId)
                    + "\t"
                    + str(Work1)
                    + "\t"
                    + "  "
                    + str(Index.Need)
                    + "\t"
                    + " "
                    + str(Index.Allocation)
                    + "\t"
                    + "  "
                    + str(Work1 + Index.Allocation)
                    + "\t"
                    + "        "
                    + str(Index.finish)
                )
                Work1 += Index.Allocation
            return ProcessId

        if Flag == 0:
            print("此系统不安全！")
            return -1


def RunBankerAlgorithm(ProcessList):  # 银行家算法
    InitialAvailable = np.array([3, 3, 2], dtype=int)

    len(ProcessList[0].Need)
    Count = 0  # 时间T
    while True:
        ProcessId = 0
        Available = copy.deepcopy(InitialAvailable)
        ProcessList = copy.deepcopy(ProcessList)
        RequestVector = np.array([0, 0, 0], dtype=int)
        if Count > 0:
            RequestChangeChoice = int(input("是否更改某一个进程的请求向量(0:不改变 1:改变)"))
            if RequestChangeChoice == 1:
                ProcessId = int(input("请输入你要改变的进程序号(0开始)"))
                print("请输入它的请求向量")
                while True:
                    RequestVector = np.array(input().split(), dtype=int)
                    if Compare(RequestVector, ProcessList[ProcessId].Need) == 0:
                        print("输入的请求向量超过了宣布的最大值，无效！请重新输入")
                    elif Compare(RequestVector, Available) == 0:
                        print("输入的请求资源大于可用资源，请进程%d等待并重新输入" % ProcessId)
                    else:
                        break

        for Index in range(len(ProcessList)):
            ResourceRequest = (
                copy.deepcopy(RequestVector) if ProcessId == Index and Count > 0 else ProcessList[Index].Need
            )

            if Compare(ResourceRequest, Available) == 1:
                Available -= ResourceRequest
                ProcessList[Index].Allocation += ResourceRequest
                ProcessList[Index].Need -= ResourceRequest
                Work = Available
                SafetyResult = IsSafe(ProcessList, Work, ProcessId)
                if SafetyResult != -1:
                    Count += 1
                if Count > 1:
                    ProcessList[Index].finish = True
                    ProcessList[Index].Allocation += ResourceRequest
                    ProcessList[Index].Need -= ResourceRequest
                    InitialAvailable -= ResourceRequest
                break


def Main():
    Count = int(input("请输入进程数:"))
    MiddleValue = int(input("请输入资源种类的数量:"))
    ProcessList = []
    Init(ProcessList, Count, MiddleValue)
    RunBankerAlgorithm(ProcessList)


if __name__ == "__main__":
    Main()
