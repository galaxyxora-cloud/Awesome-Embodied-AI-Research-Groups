# Robot Arms

*机械臂*

[Back to README](../README.md) · [Research groups](../groups.md) · [Data and evaluation](../resources.md#policy-evaluation) · [UAVs](uavs.md) · [Dexterous hands](hands.md) · [Conference papers](../conference-papers.md) · [Pretrained checkpoints](../models.md)

*[返回目录](../README.md) · [研究团队](../groups.md) · [数据与评测](../resources.md#policy-evaluation) · [无人机](uavs.md) · [灵巧手](hands.md) · [顶会论文](../conference-papers.md) · [预训练权重](../models.md)*

Browse single-arm, bimanual, and mobile manipulation. End-effector pose control can differ in robot, camera, gripper, action space, and collection protocol. Browse the [dexterous hands](hands.md) page for multi-finger contact and in-hand manipulation.

*机械臂论文可按单臂、双臂与移动操作阅读。同样是末端位姿控制，机器人、相机、夹爪、动作空间和采集协议都可能不同。涉及多指接触或手内操作的工作可继续查阅[灵巧手](hands.md)。*

## Policies and Data Collection

*策略与数据采集*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Task and platform<br><sub>任务与平台</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="act"></a>[ACT / ALOHA · Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705)<br><sub>ACT / ALOHA：使用低成本硬件学习精细双臂操作</sub> | RSS 2023 · preprint link<br><sub>RSS 2023 · 预印本链接</sub> | Low-cost bimanual teleoperation and action-chunking imitation learning.<br><sub>低成本双臂遥操作和基于动作分块的模仿学习。</sub> | [Project](https://tonyzhaozh.github.io/aloha/)<br><sub>[项目](https://tonyzhaozh.github.io/aloha/)</sub> |
| <a id="diffusion-policy"></a>[Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137)<br><sub>扩散策略：通过动作扩散学习视觉运动策略</sub> | RSS 2023 · preprint link<br><sub>RSS 2023 · 预印本链接</sub> | Models conditional action trajectories with diffusion and executes them in a receding horizon.<br><sub>将动作序列建模为条件扩散分布，并在闭环控制中滚动执行。</sub> | [Project](https://diffusion-policy.cs.columbia.edu/) · [Code](https://github.com/real-stanford/diffusion_policy)<br><sub>[项目](https://diffusion-policy.cs.columbia.edu/) · [代码](https://github.com/real-stanford/diffusion_policy)</sub> |
| <a id="mobile-aloha"></a>[Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation](https://arxiv.org/abs/2401.02117)<br><sub>Mobile ALOHA：使用低成本全身遥操作学习双臂移动操作</sub> | 2024 preprint<br><sub>2024 预印本</sub> | Extends the bimanual setup to a mobile base and learns from collected mobile manipulation demonstrations.<br><sub>将双臂平台扩展到可移动底座，采集并学习移动操作。</sub> | [Project](https://mobile-aloha.github.io/)<br><sub>[项目](https://mobile-aloha.github.io/)</sub> |
| <a id="umi"></a>[Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots](https://arxiv.org/abs/2402.10329)<br><sub>通用操作接口：无需在现场放置机器人即可开展现场教学</sub> | RSS 2024 · preprint link<br><sub>RSS 2024 · 预印本链接</sub> | Collects trajectories with a handheld parallel gripper and evaluates learned policies on real arms.<br><sub>用手持平行夹爪采集操作轨迹，并在真实机械臂上训练和评估策略。</sub> | [Project](https://real.stanford.edu/umi/)<br><sub>[项目](https://real.stanford.edu/umi/)</sub> |

## Datasets and Evaluation

*数据集和评测*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Data and evaluation scope<br><sub>数据与评测范围</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="bridge"></a>[BridgeData V2: A Dataset for Robot Learning at Scale](https://proceedings.mlr.press/v229/walke23a.html)<br><sub>BridgeData V2：大规模机器人学习数据集</sub> | CoRL 2023 | Real arm trajectories with varied environments, objects, and multi-task language labels.<br><sub>真实机械臂轨迹，包含不同环境、物体与多任务语言标签。</sub> | [Data and project](https://rail-berkeley.github.io/bridgedata/)<br><sub>[数据与项目](https://rail-berkeley.github.io/bridgedata/)</sub> |
| <a id="libero"></a>[LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310)<br><sub>LIBERO：机器人终身学习的知识迁移基准</sub> | 2023 preprint<br><sub>2023 预印本</sub> | Simulated arm benchmark with spatial, object, goal, and long-horizon task suites.<br><sub>仿真机械臂操作基准，包含空间、物体、目标和长时程任务套件。</sub> | [Code](https://github.com/Lifelong-Robot-Learning/LIBERO)<br><sub>[代码](https://github.com/Lifelong-Robot-Learning/LIBERO)</sub> |
| <a id="open-x"></a>[Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864)<br><sub>Open X-Embodiment：跨本体机器人数据与 RT-X 模型</sub> | ICRA 2024 · 2023 preprint link<br><sub>ICRA 2024 · 2023 预印本链接</sub> | Cross-institution, multi-embodiment manipulation trajectories and RT-X policies.<br><sub>跨研究机构、多本体的机器人操作轨迹与 RT-X 策略。</sub> | [Data and project](https://robotics-transformer-x.github.io/)<br><sub>[数据与项目](https://robotics-transformer-x.github.io/)</sub> |
| <a id="droid"></a>[DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://arxiv.org/abs/2403.12945)<br><sub>DROID：大规模真实场景机器人操作数据集</sub> | RSS 2024 · preprint link<br><sub>RSS 2024 · 预印本链接</sub> | Real single-arm manipulation data across collectors, scenes, and tasks.<br><sub>跨采集者、场景和任务的真实单臂操作数据。</sub> | [Project and data](https://droid-dataset.github.io/)<br><sub>[项目与数据](https://droid-dataset.github.io/)</sub> |
| <a id="agibot-world"></a>[AgiBot World Colosseo](https://opendrivelab.com/AgiBot-World/)<br><sub>AgiBot World Colosseo：多任务真机操作平台</sub> | official project<br><sub>官方项目</sub> | Real-robot multi-task manipulation data and models.<br><sub>真实、多任务操作数据与模型。</sub> | [Code and data](https://github.com/OpenDriveLab/AgiBot-World)<br><sub>[代码与数据](https://github.com/OpenDriveLab/AgiBot-World)</sub> |
| <a id="robotwin"></a>[RoboTwin 2.0](https://arxiv.org/abs/2506.18088)<br><sub>RoboTwin 2.0：可扩展双臂仿真数据生成与评测</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Bimanual simulation, task randomization, and demonstration generation for policy evaluation.<br><sub>双臂仿真、任务随机化与数据生成，用于评估双臂策略。</sub> | [Code](https://github.com/D-Robotics/RoboTwin)<br><sub>[代码](https://github.com/D-Robotics/RoboTwin)</sub> |

Browse these related VLA and world-model entries. [OpenVLA](../papers/vla.md#openvla) · [π₀ series](../papers/vla.md#pi-series) · [RDT-1B](../papers/vla.md#rdt) · [DreamZero](../papers/wam.md#dreamzero) · [OpenWAM](../papers/wam.md#openwam)

*按模型查阅 [OpenVLA](../papers/vla.md#openvla)、[π₀ 系列](../papers/vla.md#pi-series)、[RDT-1B](../papers/vla.md#rdt)，以及 [DreamZero](../papers/wam.md#dreamzero)、[OpenWAM](../papers/wam.md#openwam)。*
