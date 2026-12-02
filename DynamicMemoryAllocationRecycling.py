# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

import copy

"""
动态的一个适应算法就是每次都从头开始找
循环适应就是接着后面找
最优算法就是先把空闲的按由小到大排序然后再找
最坏算法就是按由大到小排序找
"""

PSign = None
PNumber = 0
Time = 0


class Node(object):
    def __init__(self, Start, End, Length, state=1, ID=0):
        self.start = Start
        self.end = End
        self.length = Length
        self.state = state  # state为1:内存未分配
        self.Id = ID  # ID为0是未分配，其余为任务编号


def ShowList(list):
    """展示空闲分区"""
    print("空闲分区如下")
    id = 1
    for Index in range(0, len(list)):
        Pointer = list[Index]
        if Pointer.state == 1:
            print(id, " :start ", Pointer.start, " end ", Pointer.end, " length ", Pointer.length)
            id += 1


def ShowList2(list):
    """展示已分配分区"""
    print("已分配分区如下")
    for Index in range(0, len(list)):
        Pointer = list[Index]
        if Pointer.state == 0:
            print(Pointer.Id, " :start ", Pointer.start, " end ", Pointer.end, " length ", Pointer.length)


def FreeK(TaskId, Li):
    for Index in range(0, len(Li)):
        Pointer = Li[Index]
        if Pointer.Id == TaskId:
            Pointer.state = 1
            XValue = Index
            print("已释放", TaskId, " :start ", Pointer.start, " end ", Pointer.end, " length ", Pointer.length)
            break

    # 向前合并空闲块
    if XValue - 1 > 0 and Li[XValue - 1].state == 1:
        FirstValue = Node(Li[XValue - 1].start, Li[XValue].end, Li[XValue - 1].length + Li[XValue].length, 1, 0)
        del Li[XValue - 1]
        del Li[XValue - 1]
        Li.insert(XValue - 1, FirstValue)
        XValue = XValue - 1

    # 向后合并空闲块
    if XValue + 1 < len(Li) and Li[XValue + 1].state == 1:
        FirstValue = Node(Li[XValue].start, Li[XValue + 1].end, Li[XValue].length + Li[XValue + 1].length, 1, 0)
        del Li[XValue]
        del Li[XValue]
        Li.insert(XValue, FirstValue)
    ShowList(Li)


# 首次适应算法
def Alloc0(TaskId, Tasklength, list):
    for Index in range(0, len(list)):
        Pointer = list[Index]
        if Pointer.state == 1 and Pointer.length > Tasklength:
            Node2 = Node(Pointer.start + Tasklength, Pointer.end, Pointer.length - Tasklength, 1, 0)
            FirstValue = Node(Pointer.start, Pointer.start + Tasklength - 1, Tasklength, state=0, ID=TaskId)
            print(
                "已分配",
                FirstValue.Id,
                " :start ",
                FirstValue.start,
                " end ",
                FirstValue.end,
                " length ",
                FirstValue.length,
            )
            del list[Index]
            list.insert(Index, Node2)
            list.insert(Index, FirstValue)
            # showList(list)
            return
        if Pointer.state == 1 and Pointer.length == Tasklength:
            print("已分配", TaskId, " :start ", Pointer.start, " end ", Pointer.end, " length ", Pointer.length)
            Pointer.state = 0
            ShowList(list)
            return
    print("内存空间不足")


# 循环首次适应算法
def Alloc1(TaskId, Tasklength, list):
    global PSign, PNumber, Time
    if Time == 0:
        PSign = list[0]
        Time = 1
    for Index in range(0, len(list)):
        Pointer = list[Index]
        if (Pointer.start - 1) == PSign.end:
            PNumber = Index
    for Index in range(PNumber, len(list)):
        Pointer = list[Index]
        if Pointer.state == 1 and Pointer.length > Tasklength:
            Node2 = Node(Pointer.start + Tasklength, Pointer.end, Pointer.length - Tasklength, 1, 0)
            FirstValue = Node(Pointer.start, Pointer.start + Tasklength - 1, Tasklength, state=0, ID=TaskId)
            print(
                "已分配",
                FirstValue.Id,
                " :start ",
                FirstValue.start,
                " end ",
                FirstValue.end,
                " length ",
                FirstValue.length,
            )
            PSign = FirstValue
            del list[Index]
            list.insert(Index, Node2)
            list.insert(Index, FirstValue)
            # showList(list)
            return
        if Pointer.state == 1 and Pointer.length == Tasklength:
            print("已分配", TaskId, " :start ", Pointer.start, " end ", Pointer.end, " length ", Pointer.length)
            Pointer.state = 0
            ShowList(list)
            return
    for Index in range(PNumber):
        Pointer = list[Index]
        if Pointer.state == 1 and Pointer.length > Tasklength:
            Node2 = Node(Pointer.start + Tasklength, Pointer.end, Pointer.length - Tasklength, 1, 0)
            FirstValue = Node(Pointer.start, Pointer.start + Tasklength - 1, Tasklength, state=0, ID=TaskId)
            PSign = FirstValue
            del list[Index]
            list.insert(Index, Node2)
            list.insert(Index, FirstValue)
            ShowList(list)
            return
        if Pointer.state == 1 and Pointer.length == Tasklength:
            Pointer.state = 0
            ShowList(list)
            return
    print("内存空间不足")


##最佳适应算法
def BubbleSort(list):
    # 冒泡排序
    Count = len(list)
    for Index in range(0, Count):
        for InnerIndex in range(Index + 1, Count):
            if list[Index].length < list[InnerIndex].length:
                list[Index], list[InnerIndex] = list[InnerIndex], list[Index]
    return list


def Alloc2(TaskId, Tasklength, Li):
    Queue = copy.copy(Li)
    Queue = BubbleSort(Queue)
    Text = -1
    Ss12 = -1
    for Index in range(0, len(Queue)):
        Pointer = Queue[Index]
        if Pointer.state == 1 and Pointer.length > Tasklength:
            Text = Pointer.start
        elif Pointer.state == 1 and Pointer.length == Tasklength:
            Ss12 = Pointer.start
    if Text == -1 and Ss12 == -1:
        print("内存空间不足")
        return
    for Index in range(0, len(Li)):
        Pointer = Li[Index]
        if Pointer.start == Text:
            Node2 = Node(Pointer.start + Tasklength, Pointer.end, Pointer.length - Tasklength, 1, 0)
            FirstValue = Node(Pointer.start, Pointer.start + Tasklength - 1, Tasklength, state=0, ID=TaskId)
            print(
                "已分配",
                FirstValue.Id,
                " :start ",
                FirstValue.start,
                " end ",
                FirstValue.end,
                " length ",
                FirstValue.length,
            )
            del Li[Index]
            Li.insert(Index, Node2)
            Li.insert(Index, FirstValue)
            # showList(li)
            return
        elif Pointer.start == Ss12:
            print("已分配", TaskId, " :start ", Pointer.start, " end ", Pointer.end, " length ", Pointer.length)
            Pointer.state = 0
            ShowList(Li)
            return


##最坏适应算法
def BubbleSort2(list):
    # 冒泡排序
    Count = len(list)
    for Index in range(0, Count):
        for InnerIndex in range(Index + 1, Count):
            if list[Index].length > list[InnerIndex].length:
                list[Index], list[InnerIndex] = list[InnerIndex], list[Index]
    return list


def Alloc3(TaskId, Tasklength, Li):
    Queue = copy.copy(Li)
    Queue = BubbleSort2(Queue)
    Text = -1
    Ss12 = -1
    for Index in range(0, len(Queue)):
        Pointer = Queue[Index]
        if Pointer.state == 1 and Pointer.length > Tasklength:
            Text = Pointer.start
        elif Pointer.state == 1 and Pointer.length == Tasklength:
            Ss12 = Pointer.start
    if Text == -1 and Ss12 == -1:
        print("内存空间不足")
        return
    for Index in range(0, len(Li)):
        Pointer = Li[Index]
        if Pointer.start == Text:
            Node2 = Node(Pointer.start + Tasklength, Pointer.end, Pointer.length - Tasklength, 1, 0)
            FirstValue = Node(Pointer.start, Pointer.start + Tasklength - 1, Tasklength, state=0, ID=TaskId)
            print(
                "已分配",
                FirstValue.Id,
                " :start ",
                FirstValue.start,
                " end ",
                FirstValue.end,
                " length ",
                FirstValue.length,
            )
            del Li[Index]
            Li.insert(Index, Node2)
            Li.insert(Index, FirstValue)
            # showList(li)
            return
        elif Pointer.start == Ss12:
            print("已分配", TaskId, " :start ", Pointer.start, " end ", Pointer.end, " length ", Pointer.length)
            Pointer.state = 0
            ShowList(Li)
            return


if __name__ == "__main__":
    while True:
        try:
            XValue = int(input("请选择:0首次适应算法，1循环首次适应算法，2最佳适应算法，3最坏适应算法,4退出程序"))
            # 从0位置开始，639位置结束，长度为640
            FirstValue = Node(0, 639, 640, state=1, ID=0)
            SecondValue = []
            SecondValue.append(FirstValue)
            if XValue == 0:
                AutoNumber1 = int(input("请选择运行示例（0）还是手动分配内存（1）"))
                if AutoNumber1 == 0:
                    Alloc0(1, 130, SecondValue)
                    Alloc0(2, 60, SecondValue)
                    Alloc0(3, 100, SecondValue)
                    ShowList2(SecondValue)
                    FreeK(2, SecondValue)
                    Alloc0(4, 200, SecondValue)
                    ShowList2(SecondValue)
                    FreeK(3, SecondValue)
                    FreeK(1, SecondValue)
                    ShowList2(SecondValue)
                    Alloc0(5, 140, SecondValue)
                    Alloc0(6, 60, SecondValue)
                    Alloc0(7, 50, SecondValue)
                    FreeK(6, SecondValue)
                    ShowList2(SecondValue)
                while True and AutoNumber1:
                    print("")
                    Sele0 = int(
                        input("请选择:1、分配内存 2、释放分区 3、展示空闲分区表 4、展示已分配分区表 5、退出程序")
                    )
                    if Sele0 == 1:
                        DatabaseId = int(input("请输入要分配任务的ID"))
                        IdSize = int(input("请输入要该任务需要的内存大小"))
                        Alloc0(DatabaseId, IdSize, SecondValue)
                    elif Sele0 == 2:
                        FrId = int(input("请输入要释放任务的ID"))
                        FreeK(FrId, SecondValue)
                    elif Sele0 == 3:
                        ShowList(SecondValue)
                    elif Sele0 == 4:
                        ShowList2(SecondValue)
                    elif Sele0 == 5:
                        break
                    else:
                        print("请重新输入")
            elif XValue == 1:
                AutoNumber1 = int(input("请选择运行示例（0）还是手动分配内存（1）"))
                if AutoNumber1 == 0:
                    Alloc1(1, 130, SecondValue)
                    Alloc1(2, 60, SecondValue)
                    Alloc1(3, 100, SecondValue)
                    FreeK(2, SecondValue)
                    Alloc1(4, 200, SecondValue)
                    FreeK(3, SecondValue)
                    FreeK(1, SecondValue)
                    Alloc1(5, 140, SecondValue)
                    Alloc1(6, 60, SecondValue)
                    Alloc1(7, 50, SecondValue)
                    FreeK(6, SecondValue)
                    ShowList2(SecondValue)
                while True and AutoNumber1:
                    print("")
                    Sele0 = int(
                        input("请选择:1、分配内存 2、释放分区 3、展示空闲分区表 4、展示已分配分区表 5、退出程序")
                    )
                    if Sele0 == 1:
                        DatabaseId = int(input("请输入要分配任务的ID"))
                        IdSize = int(input("请输入要该任务需要的内存大小"))
                        Alloc1(DatabaseId, IdSize, SecondValue)
                    elif Sele0 == 2:
                        FrId = int(input("请输入要释放任务的ID"))
                        FreeK(FrId, SecondValue)
                    elif Sele0 == 3:
                        ShowList(SecondValue)
                    elif Sele0 == 4:
                        ShowList2(SecondValue)
                    elif Sele0 == 5:
                        break
                    else:
                        print("请重新输入")
            elif XValue == 2:
                AutoNumber1 = int(input("请选择运行示例（0）还是手动分配内存（1）"))
                if AutoNumber1 == 0:
                    Alloc2(1, 130, SecondValue)
                    Alloc2(2, 60, SecondValue)
                    Alloc2(3, 100, SecondValue)
                    FreeK(2, SecondValue)
                    Alloc2(4, 200, SecondValue)
                    FreeK(3, SecondValue)
                    FreeK(1, SecondValue)
                    Alloc2(5, 140, SecondValue)
                    Alloc2(6, 60, SecondValue)
                    Alloc2(7, 50, SecondValue)
                    FreeK(6, SecondValue)
                    ShowList2(SecondValue)
                while True and AutoNumber1:
                    print("")
                    Sele0 = int(
                        input("请选择:1、分配内存 2、释放分区 3、展示空闲分区表 4、展示已分配分区表 5、退出程序")
                    )
                    if Sele0 == 1:
                        DatabaseId = int(input("请输入要分配任务的ID"))
                        IdSize = int(input("请输入要该任务需要的内存大小"))
                        Alloc2(DatabaseId, IdSize, SecondValue)
                    elif Sele0 == 2:
                        FrId = int(input("请输入要释放任务的ID"))
                        FreeK(FrId, SecondValue)
                    elif Sele0 == 3:
                        ShowList(SecondValue)
                    elif Sele0 == 4:
                        ShowList2(SecondValue)
                    elif Sele0 == 5:
                        break
                    else:
                        print("请重新输入")
            elif XValue == 3:
                AutoNumber1 = int(input("请选择运行示例（0）还是手动分配内存（1）"))
                if AutoNumber1 == 0:
                    Alloc3(1, 130, SecondValue)
                    Alloc3(2, 60, SecondValue)
                    Alloc3(3, 100, SecondValue)
                    FreeK(2, SecondValue)

                    Alloc3(4, 200, SecondValue)
                    FreeK(3, SecondValue)
                    FreeK(1, SecondValue)
                    Alloc3(5, 140, SecondValue)
                    Alloc3(6, 60, SecondValue)
                    Alloc3(7, 50, SecondValue)
                    FreeK(6, SecondValue)
                    ShowList2(SecondValue)
                while True and AutoNumber1:
                    print("")
                    Sele0 = int(
                        input("请选择:1、分配内存 2、释放分区 3、展示空闲分区表 4、展示已分配分区表 5、退出程序")
                    )
                    if Sele0 == 1:
                        DatabaseId = int(input("请输入要分配任务的ID"))
                        IdSize = int(input("请输入要该任务需要的内存大小"))
                        Alloc3(DatabaseId, IdSize, SecondValue)
                    elif Sele0 == 2:
                        FrId = int(input("请输入要释放任务的ID"))
                        FreeK(FrId, SecondValue)
                    elif Sele0 == 3:
                        ShowList(SecondValue)
                    elif Sele0 == 4:
                        ShowList2(SecondValue)
                    elif Sele0 == 5:
                        break
                    else:
                        print("请重新输入")
            elif XValue == 4:
                break
            else:
                print("请输入正确的选项")
                continue
        except (ValueError, TypeError, KeyError, IndexError):
            print("请输入正确的选项")
