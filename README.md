#weijinzi
<!-- 【前因后果】 -->
<!-- 外部免费 CPU 盘点得出结论：本机唯一可立即动用的渠道是 GitHub Actions。 -->
<!-- 但"公开仓 runner 4 核 16GB 免费不限分钟"来自公开资料，需要自己跑一次实测确认口径。 -->
<!-- 于是建这个公开仓库，只放不含敏感数据的 smoke workflow，验证真实规格与并发表现。 -->
<!-- 本仓库是「外部免费CPU」项目下的独立子仓，不属于任何科研实验目录。 -->
<!-- 【内容简介】 -->
<!-- .github/workflows/smoke.yml：push 或手动触发，打印 nproc/lscpu/内存/磁盘 + 单核与多进程基准。 -->
<!-- README：仓库用途与实测结论占位，实测后回填。 -->
---

# free-cpu-runner

外部免费 CPU 实测仓库：验证 GitHub Actions 公开仓 standard runner 的真实规格。

- 触发：push 到 `main` 或 GitHub Actions 页面手动 `workflow_dispatch`
- 内容：`.github/workflows/smoke.yml`（机器规格 + sha256 单核/并行基准）
- 公开范围：仅此最小测试脚本，不含任何实验代码或数据
