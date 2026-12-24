#weijinzi
# 【前因后果】
# 2026-12-24 实测 GitHub Actions 公开仓 runner 时，multiprocessing 在 `python3 - <<PY` 的 stdin 脚本里失败
# （fork/forkserver 无法重新导入 <stdin>），故把基准脚本落成独立文件 bench.py。
# 同时用它测单核/多进程并行吞吐，验证 runner 的真实可用核数。
# 【内容简介】
# 单核 sha256 基准 + 1/2/4/8 进程并行吞吐；输出纯文本，供 workflow 日志采集。
import multiprocessing as mp
import os
import hashlib
import time


def _work(_):
    h = b"x" * 1000
    n = 100000
    t = time.time()
    for _ in range(n):
        h = hashlib.sha256(h).digest()
    return n / (time.time() - t)


def main():
    h = b"x" * 1000
    n = 200000
    t = time.time()
    for _ in range(n):
        h = hashlib.sha256(h).digest()
    print(f"single_core_sha256_loops_per_sec={n/(time.time()-t):.0f}")
    print("cpu_count:", os.cpu_count())
    for p in (1, 2, 4, 8):
        t = time.time()
        with mp.Pool(p) as pool:
            rates = pool.map(_work, range(p))
        wall = time.time() - t
        print(f"procs={p} wall={wall:.2f}s total_rate={sum(rates):.0f} per_proc={sum(rates)/p:.0f}")


if __name__ == "__main__":
    main()
