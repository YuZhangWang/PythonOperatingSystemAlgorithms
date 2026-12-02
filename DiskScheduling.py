# @author: YuZhangWang
# @date: 2022-02-13 17:31:55
# @link: https://yuzhang.wang/

"""
Disk scheduling algorithms:
1. First Come First Served (FCFS)
2. Shortest Seek Time First (SSTF)
3. SCAN (elevator algorithm)
4. Circular SCAN (C-SCAN)
"""

from __future__ import annotations

from pathlib import Path

DefaultFileName = Path("data")
DefaultStartTrack = 53
DefaultRequests = [98, 138, 37, 122, 14, 124, 65, 67]


def LoadRequests(FileName: Path) -> tuple[int, list[int]]:
    """Read the start track and requested tracks from a text file."""
    if not FileName.is_file():
        raise FileNotFoundError(f"找不到磁道数据文件：{FileName}")

    Lines = [Line.strip() for Line in FileName.read_text(encoding="utf-8").splitlines() if Line.strip()]
    if len(Lines) < 2:
        raise ValueError("数据文件至少需要起始磁道和一组请求磁道")

    StartTrack = int(Lines[0])
    Requests = [int(Value) for Value in Lines[1].split()]
    if not Requests:
        raise ValueError("请求磁道列表不能为空")
    return StartTrack, Requests


def RestoreDefaultData(FileName: Path) -> None:
    """Write deterministic sample data for repeatable runs."""
    Content = f"{DefaultStartTrack}\n{' '.join(str(Value) for Value in DefaultRequests)}\n"
    FileName.write_text(Content, encoding="utf-8")


def CalculateSeekSequence(
    StartTrack: int,
    Requests: list[int],
) -> tuple[list[int], int]:
    """FCFS services requests in their original order."""
    CurrentTrack = StartTrack
    Sequence = []
    TotalDistance = 0
    for RequestedTrack in Requests:
        TotalDistance += abs(RequestedTrack - CurrentTrack)
        Sequence.append(RequestedTrack)
        CurrentTrack = RequestedTrack
    return Sequence, TotalDistance


def CalculateSstfSequence(
    StartTrack: int,
    Requests: list[int],
) -> tuple[list[int], int]:
    """Always service the nearest pending track."""
    CurrentTrack = StartTrack
    PendingTracks = list(Requests)
    Sequence = []
    TotalDistance = 0
    while PendingTracks:
        NearestTrack = min(PendingTracks, key=lambda Track: abs(Track - CurrentTrack))
        TotalDistance += abs(NearestTrack - CurrentTrack)
        Sequence.append(NearestTrack)
        PendingTracks.remove(NearestTrack)
        CurrentTrack = NearestTrack
    return Sequence, TotalDistance


def CalculateScanSequence(
    StartTrack: int,
    Requests: list[int],
    MaximumTrack: int = 199,
) -> tuple[list[int], int]:
    """Move upward first, then reverse at the end of the disk."""
    CurrentTrack = StartTrack
    SortedTracks = sorted(Requests)
    HigherTracks = [Track for Track in SortedTracks if Track >= CurrentTrack]
    LowerTracks = [Track for Track in SortedTracks if Track < CurrentTrack]

    Sequence = HigherTracks + [MaximumTrack] + list(reversed(LowerTracks))
    TotalDistance = 0
    for TargetTrack in Sequence:
        TotalDistance += abs(TargetTrack - CurrentTrack)
        CurrentTrack = TargetTrack
    return Sequence, TotalDistance


def CalculateCScanSequence(
    StartTrack: int,
    Requests: list[int],
    MaximumTrack: int = 199,
) -> tuple[list[int], int]:
    """Move upward, jump back to zero, then continue upward."""
    CurrentTrack = StartTrack
    SortedTracks = sorted(Requests)
    HigherTracks = [Track for Track in SortedTracks if Track >= CurrentTrack]
    LowerTracks = [Track for Track in SortedTracks if Track < CurrentTrack]

    Sequence = HigherTracks + [MaximumTrack, 0] + LowerTracks
    TotalDistance = 0
    for TargetTrack in Sequence:
        TotalDistance += abs(TargetTrack - CurrentTrack)
        CurrentTrack = TargetTrack
    return Sequence, TotalDistance


def PrintSchedule(
    AlgorithmName: str,
    StartTrack: int,
    Sequence: list[int],
    TotalDistance: int,
) -> None:
    """Print the service order and average seek distance."""
    print(f"\n{AlgorithmName}")
    print(f"起始磁道: {StartTrack}")
    print("访问顺序: " + " -> ".join(str(Track) for Track in Sequence))
    print("移动距离: " + " -> ".join(str(Value) for Value in CalculateMoveDistances(StartTrack, Sequence)))
    print(f"总寻道长度: {TotalDistance}")
    print(f"平均寻道长度: {TotalDistance / len(Sequence):.1f}")


def CalculateMoveDistances(StartTrack: int, Sequence: list[int]) -> list[int]:
    """Return each individual seek distance for display."""
    Distances = []
    CurrentTrack = StartTrack
    for TargetTrack in Sequence:
        Distances.append(abs(TargetTrack - CurrentTrack))
        CurrentTrack = TargetTrack
    return Distances


def SelectAlgorithm() -> str:
    """Ask for a validated algorithm name."""
    Choices = {
        "1": "FCFS",
        "2": "SSTF",
        "3": "SCAN",
        "4": "C-SCAN",
    }
    print("1. FCFS")
    print("2. SSTF")
    print("3. SCAN")
    print("4. C-SCAN")
    while True:
        Selection = input("请选择调度算法(1-4): ").strip()
        if Selection in Choices:
            return Choices[Selection]
        print("请输入 1 到 4 之间的数字。")


def RunAlgorithm(
    AlgorithmName: str,
    StartTrack: int,
    Requests: list[int],
) -> None:
    """Dispatch to the selected disk scheduling algorithm."""
    Calculators = {
        "FCFS": CalculateSeekSequence,
        "SSTF": CalculateSstfSequence,
        "SCAN": CalculateScanSequence,
        "C-SCAN": CalculateCScanSequence,
    }
    Sequence, TotalDistance = Calculators[AlgorithmName](StartTrack, Requests)
    PrintSchedule(AlgorithmName, StartTrack, Sequence, TotalDistance)


if __name__ == "__main__":
    if not DefaultFileName.is_file():
        RestoreDefaultData(DefaultFileName)
    StartTrackValue, RequestedTracks = LoadRequests(DefaultFileName)
    SelectedAlgorithm = SelectAlgorithm()
    RunAlgorithm(SelectedAlgorithm, StartTrackValue, RequestedTracks)
