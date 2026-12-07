# UAVs / 无人机

[返回目录](../README.md) · [研究团队](../groups.md) · [数据与评测](../resources.md#policy-evaluation) · [机械臂](arms.md) · [灵巧手](hands.md) · [顶会论文](../conference-papers.md)

**空中 VLN** 根据语言指令完成航路、目标或地标导航。**飞行 VLA** 将视觉和语言映射为飞行控制或连续运动命令。**空中操作** 还需要处理机体与机械臂或末端执行器的协同。比较论文时，可以对照仿真或真机、输入视角、动作接口和停机条件。

## 导航与飞控

| 论文 | 来源版本 | 任务与平台 | 项目资源 |
| --- | --- | --- | --- |
| <a id="aerialvln"></a>[AerialVLN: Vision-and-Language Navigation for UAVs](https://arxiv.org/abs/2308.06735) | ICCV 2023 · 预印本链接 | 在仿真城市环境中建立空中语言导航数据与任务，包含人类标注的飞行路径和指令。 | [基准与代码](https://github.com/AirVLN/AirVLN) |
| <a id="traveluav"></a>[TravelUAV · Towards Realistic UAV Vision-Language Navigation: Platform, Benchmark, and Methodology](https://arxiv.org/abs/2410.07087) | 2024 预印本 · ICLR 2025 | OpenUAV 仿真平台与 TravelUAV 基准，覆盖语言指令、视觉观察和飞行轨迹。 | [代码与数据](https://github.com/buaa-colalab/TravelUAV) |
| <a id="aeroduo"></a>[AeroDuo: Aerial Duo for UAV-based Vision and Language Navigation](https://aiskyeye.com/wp-content/uploads/2025/09/AeroDuo.pdf) | ACM MM 2025 | 结合高层语言导航与局部几何导航，研究连续无人机导航。 | [代码](https://github.com/buaa-colalab/AeroDuo) |
| <a id="openvln"></a>[OpenVLN: Open-world Aerial Vision-Language Navigation](https://arxiv.org/abs/2511.06182) | 2025 预印本 | 用强化学习研究开放世界、长航程的空中语言导航。 | |
| <a id="aerialvla"></a>[AerialVLA: A Vision-Language-Action Model for UAV Navigation via Minimalist End-to-End Control](https://arxiv.org/abs/2603.14363) | 2026 预印本 | 将视觉和语言输入映射为连续运动命令与降落信号，在 TravelUAV 测试。 | [AeroVLA+ 后续预印本](https://arxiv.org/abs/2612.03001) |

## 空中操作

| 论文 | 来源版本 | 任务与平台 | 项目资源 |
| --- | --- | --- | --- |
| <a id="air-vla"></a>[AIR-VLA: Vision-Language-Action Systems for Aerial Manipulation](https://proceedings.mlr.press/v306/sun26an.html) | ICML 2026 | 面向飞行器与机械臂耦合的空中操作，提供基准、数据和专用动作解码结构。 | [PMLR 正文](https://proceedings.mlr.press/v306/sun26an.html) |
| [AIR-VLA+: Decoupling Movement and Manipulation via Cascaded Dual-Action Decoders with Asymmetric MoE for Aerial Robots](https://arxiv.org/abs/2606.12859) | 2026 预印本 | 将飞行运动和操作动作分解到级联解码器中。 | |
