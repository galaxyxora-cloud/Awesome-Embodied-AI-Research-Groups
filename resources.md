# Data, Benchmarks & Tools / 数据、基准与工具

[返回目录](README.md) · [VLA](papers/vla.md) · [WAM](papers/wam.md) · [研究团队](groups.md)

[训练数据](#training-data) · [机器人策略评测](#policy-evaluation) · [世界模型评测](#world-model-evaluation) · [训练与部署工具](#training-tools)

<a id="training-data"></a>

## 训练数据 / Training Data

| 类型 | 资源 | 数据和适用范围 |
| --- | --- | --- |
| 多本体真机示范 | [Open X-Embodiment](embodiments/arms.md#open-x) · [RoboMIND](https://arxiv.org/abs/2412.13877) | 跨本体操作轨迹。RoboMIND 提供多视角观察、机器人状态和语言描述。 |
| 机械臂真机示范 | [BridgeData V2](embodiments/arms.md#bridge) · [DROID](embodiments/arms.md#droid) · [AgiBot World](embodiments/arms.md#agibot-world) | 多地点或多任务的真实操作数据，需对照机器人配置和动作字段。 |
| 人手或手持采集 | [UMI](embodiments/arms.md#umi) · [DexUMI](embodiments/hands.md#dexumi) | UMI 面向手持平行夹爪采集，DexUMI 用人手示范学习多指机器人手操作。 |
| 仿真数据 | [RoboTwin 2.0](embodiments/arms.md#robotwin) · [DexGraspNet](embodiments/hands.md#dexgraspnet) | 前者生成双臂任务轨迹，后者提供模拟多指抓取数据。 |
| 空中导航 | [AerialVLN](embodiments/uavs.md#aerialvln) · [TravelUAV](embodiments/uavs.md#traveluav) | 带语言指令的航迹与视觉观测，可按已见和未见场景查对应协议。 |

<a id="policy-evaluation"></a>

## 机器人策略评测 / Robot Policy Evaluation

| 对象 | 基准 | 评测重点 |
| --- | --- | --- |
| 无人机 | [AerialVLN](embodiments/uavs.md#aerialvln) · [TravelUAV](embodiments/uavs.md#traveluav) · [AIR-VLA](embodiments/uavs.md#air-vla) | 前两项评估语言导航，AIR-VLA 面向空中操作。 |
| 单臂与长时程操作 | [LIBERO](embodiments/arms.md#libero) · [CALVIN](https://arxiv.org/abs/2112.03227) | LIBERO 按任务套件考察迁移与泛化，CALVIN 考察连续完成多条语言指令。 |
| 语言条件操作与推理 | <a id="vlabench"></a>[VLABench](https://arxiv.org/abs/2412.18194) · [代码](https://github.com/OpenMOSS/VLABench) | 评估多步推理和语言条件操作，并提供自动生成的训练数据。 |
| 双臂操作 | [RoboTwin 2.0](embodiments/arms.md#robotwin) | 双臂协同与环境随机化。 |
| 多指手操作 | [DexArt](embodiments/hands.md#dexart) · [UniDex](embodiments/hands.md#unidex) | 分别关注关节物体操作和跨灵巧手的通用控制。 |

比较结果时至少核对任务套件、训练数据、测试划分和本体设置。导航、单臂抓放与多指手内操作的成功率对应各自的任务定义。

<a id="world-model-evaluation"></a>

## 世界模型评测 / World Model Evaluation

| 资源 | 评测重点 |
| --- | --- |
| [WorldArena](https://arxiv.org/abs/2602.08971) · [项目](https://world-arena.ai/) | 同时衡量生成视频的感知质量和作为数据生成器、策略评估器、动作规划器的效用。 |
| [Physics-IQ](https://arxiv.org/abs/2501.09038) · [代码](https://github.com/google-deepmind/physics-iq-benchmark) | 通过视频续写检查模型对物理规律的预测。 |
| [OpenMOSS WAM 榜单](https://openmoss.ai/Awesome-WAM/leaderboard/) | 按基准查阅公开报告的 WAM 结果，并跳转回论文核对实验设置。 |

<a id="training-tools"></a>

## 训练与部署工具 / Training & Deployment Tools

| 工具 | 作用 |
| --- | --- |
| [LeRobot](https://github.com/huggingface/lerobot) | 机器人数据采集、数据格式、策略训练与部署。 |
| [openpi](https://github.com/Physical-Intelligence/openpi) | Physical Intelligence 的 VLA 权重、微调与推理接口。 |
| <a id="easywam"></a>[EasyWAM](https://github.com/OpenMOSS/EasyWAM) | 统一的 WAM 训练、微调和评测框架。 |
| [SimpleVLA-RL](https://github.com/PRIME-RL/SimpleVLA-RL) | 面向 VLA 的强化学习训练与评估工具。 |
| [VLA Handbook · 部署导航](https://github.com/sou350121/VLA-Handbook/blob/main/deployment/README.md) | 真机硬件、观测同步与部署经验的中文阅读入口。 |
