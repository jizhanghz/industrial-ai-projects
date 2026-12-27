"""《跟我用 AI 做项目》V3.1 文件检查。离线、只读，不需要解压密码。"""
import argparse
import hashlib
from pathlib import Path

CHECKSUMS = {
    "01-lab.7z": "c3b831b163ccd6feca88174fe414243bae2f6f1b38d060fad5ef877493d55e21",
    "02-InkCheck-V3.7z": "edf272a422c39e844d4a12754d5b210c63151b8d1698b2c959f4ad31335eecaf",
    "02-lab.7z": "132ab54507dd20570f8c6583f41401c5ac6104f55c9889f8acb7a0f94d234007",
    "03-HelmetFrame-V3.7z": "a80d90b3ba839664c263c243cb80e96718b1ed2060ac8514c420b96513b84369",
    "03-lab.7z": "421a886b3baf0fa5fc9b2bef8e087fb0c44990849d02c4142499bc1c38d3fb0e",
    "04-WeaveStation-V3.7z": "02d8af83cecfc1c0d9f93a281ce1844add7be287dbd54de1130bb0f077406bf8",
    "04-lab.7z": "d7363b37603032b502fcdb562f6b1d17ccded9d9fbac5a12f1f3a30152199b1d",
    "05-ShiftBrief-V3-Core.7z": "5cd9b605b00ac090297f9f8d8633199940e372ab627eb1213a106686371d7570",
    "05-lab.7z": "d4c92e6b4112cc76fa1aac33a6e405e72e281113faec6e592bf94fc469deecc5",
    "06-ManualDesk-V3-Core.7z": "ea77609fd2620810e68ba364e4cc0d2778d0bcee5d905e34f21d559b859389a9",
    "06-lab.7z": "7547d9e7107bfe2ebc8a5136a02a49a320201c42127d3e75f7fd11d8739c7bc6",
    "07-TraceAgent-V3-Core.7z": "2dc780a130f73a46d9a0020efda1c8cc2378fa0b01bfcc62cf0daf042fa26d7c",
    "07-lab.7z": "4a58b1c0ed7afb0dccf8dae25d6590b8191f9733b3aa88d1ccda439590623701",
    "08-DialEdge-V3.7z": "e2692e108b2c595205334990c543b20eccfd00adbe81cf00ebdfbc0267a75ab4",
    "08-lab.7z": "1dc23cce82b994b057b937d6dd3556c1c77f7b328026728c194480b7d1bede32",
    "M2-Screw-Inspection-V3.7z": "31100e83cc8da06443fb09eba99443fd4cf466d5d7341b516e4a53d9f1025771",
    "qwen2.5-0.5b-instruct-q4_k_m.gguf": "74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db"
}


def expected(issue, main_only):
    prefix = "M2-" if issue == 1 else f"{issue:02}-"
    main = next(name for name in CHECKSUMS
                if name.startswith(prefix) and name.endswith(("V3.7z", "V3-Core.7z")))
    yield "downloads", main
    if not main_only:
        yield "labs", f"{issue:02}-lab.7z"
    if issue in (5, 6, 7):
        yield "downloads", next(n for n in CHECKSUMS if n.endswith(".gguf"))


def check(folder, group, name):
    # 支持下载到同一个目录，也支持在仓库快照中运行。
    path = folder / name
    try:
        if not path.is_file():
            path = folder / group / name
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
    except FileNotFoundError:
        print(f"[缺少] {name}  请核对期号、完整文件名和下载目录。")
        return False
    except OSError as exc:
        print(f"[无法读取] {path}  {exc}")
        return False
    if digest.hexdigest() != CHECKSUMS[name]:
        print(f"[不一致] {path}  请确认已下载完整的 V3.1 文件。")
        return False
    print(f"[通过] {path}")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue", type=int, choices=range(1, 9), help="期号，例如 01")
    parser.add_argument("folder", type=Path, nargs="?", default=Path.cwd(),
                        help="下载目录，默认检查当前工作目录")
    parser.add_argument("--main-only", action="store_true", help="只跳过下篇练习包")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("请指定已存在的下载目录。")
    results = [check(args.folder, group, name)
               for group, name in expected(args.issue, args.main_only)]
    print(f"第 {args.issue:02} 期 · {sum(results)}/{len(results)} 文件与 V3.1 发布清单一致")
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
