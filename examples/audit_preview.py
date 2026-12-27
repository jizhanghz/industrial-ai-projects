"""跟我用 AI 做项目 · 螺丝质检免费实验，Python 3.10+，只用标准库。

运行演示     python audit_preview.py
验收练习     python audit_preview.py --check
只需要修改下面的 find_pairs 函数。演示用简化的数字请求号和内存库，
不连接业务系统，不读写工程文件。完整系统另有图片、版本和状态校验。
专栏导读 https://blog.csdn.net/weixin_51988935/article/details/173154391
"""
import argparse
import sqlite3
from contextlib import closing


def find_pairs(bad: dict[int, int]) -> list[tuple[int, int]]:
    """练习：同批任务 a 错挂了 b 的单，记为 bad[a] = b。

    只返回互相挂错的二元组，小号在前，每对只报一次，结果升序。
    正常任务和缺单均不在 bad 里。请保持 bad 不变。
    初始写法故意有错。先用 --check 看它在哪些样例上误报。
    """
    return sorted((a, b) for a, b in bad.items() if b in bad)


# 任务从 1 开始。以下每行列的是 6 个按钮各自实际打开的单号。
CASES = {
    "正常": (7, 8, 9, 10, 11, 12),
    "两件互换": (7, 11, 9, 10, 8, 12),
    "三件循环": (7, 11, 8, 10, 9, 12),
    "第 5 件缺单": (7, 11, 9, 10, 99, 12),
    "两对互换": (7, 11, 10, 9, 8, 12),
}

AUDIT = """
SELECT j.task, j.result, i.request_id
FROM jobs j
LEFT JOIN inspections i ON i.id = j.result
WHERE i.request_id IS NOT j.task
ORDER BY j.task
"""
# 这一版寻找任务原本应有的单，绕过了按钮所指的单号。
MISLEADING = AUDIT.replace("i.id = j.result", "i.request_id = j.task")


def audit(results, query=AUDIT):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE jobs(task INTEGER PRIMARY KEY, result INTEGER)")
        db.execute("CREATE TABLE inspections(id INTEGER PRIMARY KEY, request_id INTEGER)")
        db.executemany("INSERT INTO jobs VALUES (?, ?)", enumerate(results, 1))
        db.executemany("INSERT INTO inspections VALUES (?, ?)", enumerate(range(1, 7), 7))
        return db.execute(query).fetchall()


def demo():
    print("每组数字依次为 任务 / 点开的单号 / 单据原请求号。None 表示缺单。")
    for name, numbers in CASES.items():
        print(f"{name}  {audit(numbers)}")
    print("互换后按原请求号找单，错误地得到", audit(CASES["两件互换"], MISLEADING))
    print("练习：编辑 find_pairs，运行 python audit_preview.py --check。")


def check():
    expected = {
        "正常": [], "两件互换": [(2, 5)], "三件循环": [],
        "第 5 件缺单": [], "两对互换": [(2, 5), (3, 4)],
    }
    passed = 0
    for name, numbers in CASES.items():
        rows = audit(numbers)
        bad = {task: owner for task, _, owner in rows if owner is not None}
        original = bad.copy()
        got = find_pairs(bad)
        ok = got == expected[name] and bad == original
        passed += int(ok)
        print(f"{'通过' if ok else '待修正'}  {name}  返回 {got}  预期 {expected[name]}")
        if bad != original:
            print("  原始告警被修改了，请只读取 bad。")
    print(f"{passed}/{len(CASES)} 组通过")
    return 0 if passed == len(CASES) else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="检查 find_pairs 的实现")
    if parser.parse_args().check:
        raise SystemExit(check())
    demo()
