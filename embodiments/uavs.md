# UAVs

*无人机*

[Back to README](../README.md) · [UAV research groups](../groups.md#uav-groups) · [Data and evaluation](../resources.md#policy-evaluation) · [Robot arms](arms.md) · [Dexterous hands](hands.md) · [Conference papers](../conference-papers.md)

*[返回目录](../README.md) · [无人机研究团队](../groups.md#uav-groups) · [数据与评测](../resources.md#policy-evaluation) · [机械臂](arms.md) · [灵巧手](hands.md) · [顶会论文](../conference-papers.md)*

**Aerial VLN** follows language instructions to navigate routes, goals, or landmarks. **Flight VLA** maps vision and language to flight commands or continuous motion. **Aerial manipulation** also coordinates a flying body with an arm or end effector. Compare real and simulated setups, viewpoints, action interfaces, and stopping conditions.

***空中 VLN** 根据语言指令完成航路、目标或地标导航。**飞行 VLA** 将视觉和语言映射为飞行控制或连续运动命令。**空中操作** 还需要处理机体与机械臂或末端执行器的协同。比较论文时，可以对照仿真或真机、输入视角、动作接口和停机条件。*

## Navigation and Flight Control

*导航与飞控*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Task and platform<br><sub>任务与平台</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="aerialvln"></a>[AerialVLN: Vision-and-Language Navigation for UAVs](https://arxiv.org/abs/2308.06735) | ICCV 2023 · preprint link<br><sub>ICCV 2023 · 预印本链接</sub> | Simulated urban aerial navigation with human-annotated routes and instructions.<br><sub>在仿真城市环境中建立空中语言导航数据与任务，包含人类标注的飞行路径和指令。</sub> | [Benchmark and code](https://github.com/AirVLN/AirVLN)<br><sub>[基准与代码](https://github.com/AirVLN/AirVLN)</sub> |
| <a id="traveluav"></a>[TravelUAV · Towards Realistic UAV Vision-Language Navigation: Platform, Benchmark, and Methodology](https://arxiv.org/abs/2410.07087) | 2024 preprint · ICLR 2025<br><sub>2024 预印本 · ICLR 2025</sub> | OpenUAV simulation and TravelUAV benchmarking with language instructions, visual observations, and flight trajectories.<br><sub>OpenUAV 仿真平台与 TravelUAV 基准，覆盖语言指令、视觉观察和飞行轨迹。</sub> | [Code and data](https://github.com/buaa-colalab/TravelUAV)<br><sub>[代码与数据](https://github.com/buaa-colalab/TravelUAV)</sub> |
| <a id="aeroduo"></a>[AeroDuo: Aerial Duo for UAV-based Vision and Language Navigation](https://aiskyeye.com/wp-content/uploads/2025/09/AeroDuo.pdf) | ACM MM 2025 | Combines high-level language navigation and local geometric navigation for continuous UAV flight.<br><sub>结合高层语言导航与局部几何导航，研究连续无人机导航。</sub> | [Code](https://github.com/buaa-colalab/AeroDuo)<br><sub>[代码](https://github.com/buaa-colalab/AeroDuo)</sub> |
| <a id="openvln"></a>[OpenVLN: Open-world Aerial Vision-Language Navigation](https://arxiv.org/abs/2511.06182) | 2025 preprint<br><sub>2025 预印本</sub> | Uses reinforcement learning for open-world, long-horizon aerial language navigation.<br><sub>用强化学习研究开放世界、长航程的空中语言导航。</sub> |  |
| <a id="aerialvla"></a>[AerialVLA: A Vision-Language-Action Model for UAV Navigation via Minimalist End-to-End Control](https://arxiv.org/abs/2603.14363) | 2026 preprint<br><sub>2026 预印本</sub> | Maps vision and language to continuous motion and landing signals, with tests on TravelUAV.<br><sub>将视觉和语言输入映射为连续运动命令与降落信号，在 TravelUAV 测试。</sub> | [AeroVLA+ follow-up preprint](https://arxiv.org/abs/2612.03001)<br><sub>[AeroVLA+ 后续预印本](https://arxiv.org/abs/2612.03001)</sub> |

## Autonomous Flight and Exploration

*自主飞行与探索*

| Paper<br><sub>论文</sub> | Venue<br><sub>期刊</sub> | Task and platform<br><sub>任务与平台</sub> | Team and resources<br><sub>团队与资源</sub> |
| --- | --- | --- | --- |
| <a id="ego-planner"></a>[EGO-Planner: An ESDF-Free Gradient-Based Local Planner for Quadrotors](https://arxiv.org/abs/2008.08835) | IEEE RA-L 2021 | Gradient-based local planning for quadrotors without a precomputed Euclidean signed distance field.<br><sub>无需预计算欧氏符号距离场的四旋翼梯度局部规划。</sub> | [ZJU FAST Lab](../groups.md#zju-fast-lab) · [IEEE](https://ieeexplore.ieee.org/document/9309347) · [Code](https://github.com/ZJU-FAST-Lab/ego-planner)<br><sub>[浙大 FAST Lab](../groups.md#zju-fast-lab) · [IEEE](https://ieeexplore.ieee.org/document/9309347) · [代码](https://github.com/ZJU-FAST-Lab/ego-planner)</sub> |
| <a id="zju-aerial-swarm"></a>[Swarm of micro flying robots in the wild](https://doi.org/10.1126/scirobotics.abm5954) | Science Robotics 2022 | Onboard sensing, planning, and coordination for a team of micro aerial robots in unstructured environments.<br><sub>面向非结构化环境的微型无人机集群机载感知、规划与协同。</sub> | [ZJU FAST Lab](../groups.md#zju-fast-lab) · [Related code](https://github.com/ZJU-FAST-Lab/ego-planner-swarm)<br><sub>[浙大 FAST Lab](../groups.md#zju-fast-lab) · [相关代码](https://github.com/ZJU-FAST-Lab/ego-planner-swarm)</sub> |
| <a id="trofybot"></a>[TrofyBot: A Transformable Rolling and Flying Robot with High Energy Efficiency](https://zju-fast-lab.github.io/publication/conference-paper/trofly/) | ICRA 2025 | A transformable robot that switches between ground rolling and flight on a physical prototype.<br><sub>通过实体样机验证可变形机器人在地面滚动与飞行之间切换。</sub> | [ZJU FAST Lab](../groups.md#zju-fast-lab)<br><sub>[浙大 FAST Lab](../groups.md#zju-fast-lab)</sub> |
| <a id="fuel"></a>[FUEL: Fast UAV Exploration Using Incremental Frontier Structure and Hierarchical Planning](https://arxiv.org/abs/2010.11561) | IEEE RA-L 2021 | Autonomous exploration using incrementally updated frontiers and hierarchical planning.<br><sub>通过增量更新探索前沿和分层规划开展无人机自主探索。</sub> | [HKUST Aerial Robotics Group](../groups.md#hkust-aerial-robotics) · [Code](https://github.com/HKUST-Aerial-Robotics/FUEL)<br><sub>[港科大空中机器人组](../groups.md#hkust-aerial-robotics) · [代码](https://github.com/HKUST-Aerial-Robotics/FUEL)</sub> |
| <a id="super"></a>[Safety-assured high-speed navigation for MAVs](https://hub.hku.hk/handle/10722/358131) | Science Robotics 2025 | LiDAR-based navigation for a small aerial vehicle in cluttered environments.<br><sub>面向复杂障碍环境的微型飞行器激光雷达自主导航。</sub> | [HKU MaRS Lab](../groups.md#hku-mars) · [Code](https://github.com/hku-mars/SUPER)<br><sub>[港大 MaRS Lab](../groups.md#hku-mars) · [代码](https://github.com/hku-mars/SUPER)</sub> |
| <a id="swift"></a>[Champion-level drone racing using deep reinforcement learning](https://doi.org/10.1038/s41586-023-06419-4) | Nature 2023 | Learns a flight policy in simulation and uses real-world data for transfer to physical drone racing.<br><sub>在仿真中学习飞行策略，并利用真实数据将其迁移至实飞竞速。</sub> | [UZH Robotics and Perception Group](../groups.md#uzh-rpg) · [Open-access paper](https://rpg.ifi.uzh.ch/docs/Nature23_Kaufmann.pdf)<br><sub>[苏黎世大学 RPG](../groups.md#uzh-rpg) · [开放论文](https://rpg.ifi.uzh.ch/docs/Nature23_Kaufmann.pdf)</sub> |

## Aerial Manipulation

*空中操作*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Task and platform<br><sub>任务与平台</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="air-vla"></a>[AIR-VLA: Vision-Language-Action Systems for Aerial Manipulation](https://proceedings.mlr.press/v306/sun26an.html) | ICML 2026 | Benchmarks coupled aerial vehicle and arm manipulation, with data and a dedicated action decoder.<br><sub>面向飞行器与机械臂耦合的空中操作，提供基准、数据和专用动作解码结构。</sub> | [Full paper on PMLR](https://proceedings.mlr.press/v306/sun26an.html)<br><sub>[PMLR 正文](https://proceedings.mlr.press/v306/sun26an.html)</sub> |
| [AIR-VLA+: Decoupling Movement and Manipulation via Cascaded Dual-Action Decoders with Asymmetric MoE for Aerial Robots](https://arxiv.org/abs/2606.12859) | 2026 preprint<br><sub>2026 预印本</sub> | Separates flight and manipulation with cascaded decoders.<br><sub>将飞行运动和操作动作分解到级联解码器中。</sub> |  |
