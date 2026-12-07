# UAVs

*无人机*

[Back to README](../README.md) · [Research groups](../groups.md) · [Data and evaluation](../resources.md#policy-evaluation) · [Robot arms](arms.md) · [Dexterous hands](hands.md) · [Conference papers](../conference-papers.md)

*[返回目录](../README.md) · [研究团队](../groups.md) · [数据与评测](../resources.md#policy-evaluation) · [机械臂](arms.md) · [灵巧手](hands.md) · [顶会论文](../conference-papers.md)*

**Aerial VLN** follows language instructions to navigate routes, goals, or landmarks. **Flight VLA** maps vision and language to flight commands or continuous motion. **Aerial manipulation** also coordinates a flying body with an arm or end effector. Compare real and simulated setups, viewpoints, action interfaces, and stopping conditions.

***空中 VLN** 根据语言指令完成航路、目标或地标导航。**飞行 VLA** 将视觉和语言映射为飞行控制或连续运动命令。**空中操作** 还需要处理机体与机械臂或末端执行器的协同。比较论文时，可以对照仿真或真机、输入视角、动作接口和停机条件。*

## Navigation and Flight Control

*导航与飞控*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Task and platform<br><sub>任务与平台</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="aerialvln"></a>[AerialVLN: Vision-and-Language Navigation for UAVs](https://arxiv.org/abs/2308.06735)<br><sub>AerialVLN：无人机视觉语言导航</sub> | ICCV 2023 · preprint link<br><sub>ICCV 2023 · 预印本链接</sub> | Simulated urban aerial navigation with human-annotated routes and instructions.<br><sub>在仿真城市环境中建立空中语言导航数据与任务，包含人类标注的飞行路径和指令。</sub> | [Benchmark and code](https://github.com/AirVLN/AirVLN)<br><sub>[基准与代码](https://github.com/AirVLN/AirVLN)</sub> |
| <a id="traveluav"></a>[TravelUAV · Towards Realistic UAV Vision-Language Navigation: Platform, Benchmark, and Methodology](https://arxiv.org/abs/2410.07087)<br><sub>TravelUAV：真实感无人机视觉语言导航平台、基准与方法</sub> | 2024 preprint · ICLR 2025<br><sub>2024 预印本 · ICLR 2025</sub> | OpenUAV simulation and TravelUAV benchmarking with language instructions, visual observations, and flight trajectories.<br><sub>OpenUAV 仿真平台与 TravelUAV 基准，覆盖语言指令、视觉观察和飞行轨迹。</sub> | [Code and data](https://github.com/buaa-colalab/TravelUAV)<br><sub>[代码与数据](https://github.com/buaa-colalab/TravelUAV)</sub> |
| <a id="aeroduo"></a>[AeroDuo: Aerial Duo for UAV-based Vision and Language Navigation](https://aiskyeye.com/wp-content/uploads/2025/09/AeroDuo.pdf)<br><sub>AeroDuo：无人机视觉语言导航的双模块框架</sub> | ACM MM 2025 | Combines high-level language navigation and local geometric navigation for continuous UAV flight.<br><sub>结合高层语言导航与局部几何导航，研究连续无人机导航。</sub> | [Code](https://github.com/buaa-colalab/AeroDuo)<br><sub>[代码](https://github.com/buaa-colalab/AeroDuo)</sub> |
| <a id="openvln"></a>[OpenVLN: Open-world Aerial Vision-Language Navigation](https://arxiv.org/abs/2511.06182)<br><sub>OpenVLN：开放世界空中视觉语言导航</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Uses reinforcement learning for open-world, long-horizon aerial language navigation.<br><sub>用强化学习研究开放世界、长航程的空中语言导航。</sub> |  |
| <a id="aerialvla"></a>[AerialVLA: A Vision-Language-Action Model for UAV Navigation via Minimalist End-to-End Control](https://arxiv.org/abs/2603.14363)<br><sub>AerialVLA：使用极简端到端控制的无人机视觉–语言–动作模型</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Maps vision and language to continuous motion and landing signals, with tests on TravelUAV.<br><sub>将视觉和语言输入映射为连续运动命令与降落信号，在 TravelUAV 测试。</sub> | [AeroVLA+ follow-up preprint](https://arxiv.org/abs/2612.03001)<br><sub>[AeroVLA+ 后续预印本](https://arxiv.org/abs/2612.03001)</sub> |

## Aerial Manipulation

*空中操作*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Task and platform<br><sub>任务与平台</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="air-vla"></a>[AIR-VLA: Vision-Language-Action Systems for Aerial Manipulation](https://proceedings.mlr.press/v306/sun26an.html)<br><sub>AIR-VLA：用于空中操作的视觉–语言–动作系统</sub> | ICML 2026 | Benchmarks coupled aerial vehicle and arm manipulation, with data and a dedicated action decoder.<br><sub>面向飞行器与机械臂耦合的空中操作，提供基准、数据和专用动作解码结构。</sub> | [Full paper on PMLR](https://proceedings.mlr.press/v306/sun26an.html)<br><sub>[PMLR 正文](https://proceedings.mlr.press/v306/sun26an.html)</sub> |
| [AIR-VLA+: Decoupling Movement and Manipulation via Cascaded Dual-Action Decoders with Asymmetric MoE for Aerial Robots](https://arxiv.org/abs/2606.12859)<br><sub>AIR-VLA+：用不对称混合专家及级联双动作解码器分解空中运动和操作</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Separates flight and manipulation with cascaded decoders.<br><sub>将飞行运动和操作动作分解到级联解码器中。</sub> |  |
