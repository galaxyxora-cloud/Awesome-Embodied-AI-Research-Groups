# Robot Arms / 机械臂

[返回目录](../README.md) · [研究团队](../groups.md) · [数据与评测](../resources.md#policy-evaluation) · [无人机](uavs.md) · [灵巧手](hands.md) · [顶会论文](../conference-papers.md) · [预训练权重](../models.md)

机械臂论文可按单臂、双臂与移动操作阅读。同样是末端位姿控制，机器人、相机、夹爪、动作空间和采集协议都可能不同。涉及多指接触或手内操作的工作可继续查阅[灵巧手](hands.md)。

## 策略与数据采集

| 论文 | 来源版本 | 任务与平台 | 项目资源 |
| --- | --- | --- | --- |
| <a id="act"></a>[ACT / ALOHA · Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705) | RSS 2023 · 预印本链接 | 低成本双臂遥操作和基于动作分块的模仿学习。 | [项目](https://tonyzhaozh.github.io/aloha/) |
| <a id="diffusion-policy"></a>[Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137) | RSS 2023 · 预印本链接 | 将动作序列建模为条件扩散分布，并在闭环控制中滚动执行。 | [项目](https://diffusion-policy.cs.columbia.edu/) · [代码](https://github.com/real-stanford/diffusion_policy) |
| <a id="mobile-aloha"></a>[Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation](https://arxiv.org/abs/2401.02117) | 2024 预印本 | 将双臂平台扩展到可移动底座，采集并学习移动操作。 | [项目](https://mobile-aloha.github.io/) |
| <a id="umi"></a>[Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots](https://arxiv.org/abs/2402.10329) | RSS 2024 · 预印本链接 | 用手持平行夹爪采集操作轨迹，并在真实机械臂上训练和评估策略。 | [项目](https://real.stanford.edu/umi/) |

## 数据集和评测

| 论文 | 来源版本 | 数据与评测范围 | 项目资源 |
| --- | --- | --- | --- |
| <a id="bridge"></a>[BridgeData V2: A Dataset for Robot Learning at Scale](https://proceedings.mlr.press/v229/walke23a.html) | CoRL 2023 | 真实机械臂轨迹，包含不同环境、物体与多任务语言标签。 | [数据与项目](https://rail-berkeley.github.io/bridgedata/) |
| <a id="libero"></a>[LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) | 2023 预印本 | 仿真机械臂操作基准，包含空间、物体、目标和长时程任务套件。 | [代码](https://github.com/Lifelong-Robot-Learning/LIBERO) |
| <a id="open-x"></a>[Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) | ICRA 2024 · 2023 预印本链接 | 跨研究机构、多本体的机器人操作轨迹与 RT-X 策略。 | [数据与项目](https://robotics-transformer-x.github.io/) |
| <a id="droid"></a>[DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://arxiv.org/abs/2403.12945) | RSS 2024 · 预印本链接 | 跨采集者、场景和任务的真实单臂操作数据。 | [项目与数据](https://droid-dataset.github.io/) |
| <a id="agibot-world"></a>[AgiBot World Colosseo](https://opendrivelab.com/AgiBot-World/) | 官方项目 | 真实、多任务操作数据与模型。 | [代码与数据](https://github.com/OpenDriveLab/AgiBot-World) |
| <a id="robotwin"></a>[RoboTwin 2.0](https://arxiv.org/abs/2506.18088) | 2025 预印本 | 双臂仿真、任务随机化与数据生成，用于评估双臂策略。 | [代码](https://github.com/D-Robotics/RoboTwin) |

按模型查阅 [OpenVLA](../papers/vla.md#openvla)、[π₀ 系列](../papers/vla.md#pi-series)、[RDT-1B](../papers/vla.md#rdt)，以及 [DreamZero](../papers/wam.md#dreamzero)、[OpenWAM](../papers/wam.md#openwam)。
