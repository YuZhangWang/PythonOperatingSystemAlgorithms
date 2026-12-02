# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

# FIFO.py
FramePageNumber = input("请输入分配给该作业的物理页框块数：")  # 物理页框块数
PageFrame = [None] * int(FramePageNumber)  # 物理页框
InputPages = input("请输入该作业的页面走向：")
Pages = InputPages.split(" ")  # 页面走向
PageFrontNumber = len(Pages)  # 页面走向总次数
PageDesert = []  # 淘汰页面
PageMissNumber = 0  # 缺页次数

Count = 0
HelpNumber = 0
while Count < PageFrontNumber:
    print("第" + str(Count + 1) + "次：" + Pages[Count])

    IsMiss = True  # 是否缺页
    IsEmpty = True  # 是否有空位
    IsExist = False  # 物理页框中是否存在本次页面走向

    # 判断物理页框中是否存在本次页面走向
    for Page in PageFrame:
        if Pages[Count] == Page:
            IsExist = True
    if IsExist:
        print("本次页面走向，页框中已经存在！")
        print("目前物理页框中页面走向为：", end="")
        for Index in PageFrame:
            print(Index, end=" ")
        print()
        print()
        Count = Count + 1
        continue

    # 判断物理页框中有无空位
    for Page in PageFrame:
        if Page is None:
            IsEmpty = True
            break
        else:
            IsEmpty = False
    # 本次页面走向，物理页框中不存在，且有空位
    if not IsExist and IsEmpty:
        for Count in range(len(PageFrame)):
            if PageFrame[Count] is None:
                PageFrame[Count] = Pages[Count]
                break

    # 实现 FIFO 算法
    # 本次页面走向，物理页框中不存在，且没有空位
    if not IsExist and not IsEmpty:
        PageDesert.append(PageFrame[HelpNumber % int(FramePageNumber)])
        print("本次淘汰页面：" + Pages[Count])
        PageFrame[HelpNumber % int(FramePageNumber)] = Pages[Count]
        HelpNumber = HelpNumber + 1

    # 计算缺页次数
    if IsMiss:
        PageMissNumber = PageMissNumber + 1

    print("目前物理页框中页面走向为：", end="")
    for Index in PageFrame:
        print(Index, end=" ")
    print()
    print()
    Count = Count + 1

print("缺页次数：" + str(PageMissNumber) + "次")
print("一共调用：" + str(PageFrontNumber) + "次")
print("缺页中断率：" + str(PageMissNumber / PageFrontNumber * 100) + "%")
print("淘汰页面：", end="")
for Index in PageDesert:
    print(Index, end=" ")
