#weijinzi
<!-- 【前因后果】 -->
<!-- 外部免费 CPU 盘点得出结论：本机唯一可立即动用的渠道是 GitHub Actions。 -->
<!-- 但"公开仓 runner 4 核 16GB 免费不限分钟"来自公开资料，需要自己跑一次实测确认口径。 -->
<!-- 于是建这个公开仓库，只放不含敏感数据的 smoke workflow，验证真实规格与并发表现。 -->
<!-- 本仓库是「外部免费CPU」项目下的独立子仓，不属于任何科研实验目录。 -->
<!-- 【内容简介】 -->
<!-- .github/workflows/smoke.yml：push 或手动触发，打印 nproc/lscpu/内存/磁盘 + 单核与多进程基准。 -->
<!-- .github/workflows/parallel.yml：4 作业矩阵，验证并发是否真正同时运行。 -->
<!-- README：仓库用途与 2026-12-24 实测结论。 -->
---

# free-cpu-runner

外部免费 CPU 实测仓库：验证 GitHub Actions 公开仓 standard runner 的真实规格。

- 触发：push 到 `main` 或 GitHub Actions 页面手动 `workflow_dispatch`
- 内容：`.github/workflows/smoke.yml`（机器规格 + bench.py 基准）、`.github/workflows/parallel.yml`（4 并发探针）
- 公开范围：仅最小测试脚本，不含任何实验代码或数据

## 实测结论（2026-12-24）

运行记录：
- smoke 成功：run `51517567404`
- parallel-check 成功：run `51517567409`
- 首次 smoke 失败（run `51516146780`）：把多进程脚本写在 stdin 里，multiprocessing 报 `<stdin>` FileNotFoundError；修法是把基准落成 `bench.py`

真实规格：
| 项 | 实测值 |
|---|---|
| `nproc` / python `cpu_count` | 4 |
| CPU | Intel Xeon Platinum 8573C，**2 物理核 × 2 线程**（`Core(s) per socket: 2`，`Thread(s) per core: 2`） |
| 内存 | 15 GiB（可用约 14 GiB）+ 3 GiB swap |
| 系统 | Ubuntu 26.04.1 LTS |
| 单核 sha256 基准 | ≈ 2.58M loops/s |
| 1/2/4/8 进程总吞吐 | 2.61M / 4.95M / 5.28M / 5.77M loops/s（约 1× / 1.9× / 2.0× / 2.2×） |

要点：
- 4 vCPU 是 2 物理核 + 超线程，**实际算力约 2 个满速核**；按「2 个物理核」做任务规划。
- 4 作业矩阵实测：4 个作业在 2 秒内同时启动、同时运行，`nproc=4` 均为 4 → 并发确实生效。
- 免费口径：公开仓标准 runner **不限分钟**；Free 套餐并发上限 **20 个作业** → 理论上限 **20 × 4 = 80 vCPU（约 40 物理核当量）**；单作业最长 6 小时。
- 代价：公开仓的代码、日志公开，只适合放不含敏感数据的计算脚本；用途需符合 GitHub 条款（不得挖矿/挂代理等）。
