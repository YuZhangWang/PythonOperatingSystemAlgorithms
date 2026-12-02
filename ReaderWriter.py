# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

import time
import threading
from threading import Semaphore

"""
1)写-写互斥，即不能有两个写者同时进行写操作
2)读-写互斥，即不能同时有一个线程在读，而另一个线程在写
3)读-读允许，即可以有一个或多个读者在读
"""

Wmutex = Semaphore(1)
Rmutex = Semaphore(1)
Rcount = 0


def Reader(Index, Sleept, Start, StartSleep):
    time.sleep(StartSleep)
    print(
        "时间点  " + str(int(time.strftime("%S")) - Start) + "  reader  " + str(Index) + "  waiting to read\n", end=""
    )
    Rmutex.acquire()
    global Rcount
    if Rcount == 0:
        Wmutex.acquire()
    Rcount += 1
    Rmutex.release()
    print("时间点  " + str(int(time.strftime("%S")) - Start) + "  reader  " + str(Index) + "  reading\n", end="")
    time.sleep(Sleept)
    print("时间点  " + str(int(time.strftime("%S")) - Start) + "  reader  " + str(Index) + "  finish reading\n", end="")
    Rmutex.acquire()
    Rcount -= 1
    if Rcount == 0:
        Wmutex.release()
    Rmutex.release()


def Writer(Index, Sleept, Start, StartSleep):
    time.sleep(StartSleep)
    print(
        "时间点  " + str(int(time.strftime("%S")) - Start) + "  writer  " + str(Index) + "  waiting to write\n", end=""
    )
    Wmutex.acquire()
    print("时间点  " + str(int(time.strftime("%S")) - Start) + "  writer  " + str(Index) + "  writing\n", end="")
    time.sleep(Sleept)
    print("时间点  " + str(int(time.strftime("%S")) - Start) + "  writer  " + str(Index) + "  finish writing\n", end="")
    Wmutex.release()


if __name__ == "__main__":
    Index = []  # 存取线程序号
    Rwlist = []  # 存取线程类型
    StartTime = []  # 存取线程开始时间
    ContinueTime = []  # 存取线程持续时间
    with open("input.txt", "r") as SixthValue:
        Data = SixthValue.readlines()
        for XValue in Data:
            XValue = XValue.split()
            Index.append(int(XValue[0]))
            Rwlist.append(XValue[1])
            StartTime.append(int(XValue[2]))
            ContinueTime.append(int(XValue[3]))
    Start = int(time.strftime("%S"))
    print("时间点  " + str(Start - Start) + "  所有线程开始启动\n", end="")
    for Index in range(len(Rwlist)):
        print(
            "时间点  " + str(int(time.strftime("%S")) - Start) + "  线程  " + str(Index[Index]) + "  set up\n", end=""
        )
        if Rwlist[Index] == "R":
            Time = threading.Thread(target=Reader, args=(Index[Index], ContinueTime[Index], Start, StartTime[Index]))
            Time.start()
        else:
            Time = threading.Thread(target=Writer, args=(Index[Index], ContinueTime[Index], Start, StartTime[Index]))
            Time.start()
