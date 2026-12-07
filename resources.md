# Data, Benchmarks & Tools / 数据、基准与工具

[返回目录](README.md) · [VLA](papers/vla.md) · [WAM](papers/wam.md) · [研究团队](groups.md) · [预训练模型与基线](models.md) · [顶会论文](conference-papers.md)

[训练数据](#training-data) · [机器人策略评测](#policy-evaluation) · [世界模型评测](#world-model-evaluation) · [训练与部署工具](#training-tools)

<a id="training-data"></a>

## 训练数据 / Training Data

按数据角色查找下载入口。真实机器人示范可用于预训练或微调，仿真示范通常配合对应任务套件。使用原始版与转换版时，记录版本、观测字段和动作坐标。

| 数据集 | 对象与用途 | 数据入口 |
| --- | --- | --- |
| <a id="oxe-data"></a>[Open X-Embodiment](embodiments/arms.md#open-x) | 多机构、多本体真实操作轨迹，常用于通用策略预训练。 | [项目与数据说明](https://robotics-transformer-x.github.io/) |
| [BridgeData V2](embodiments/arms.md#bridge) | 多场景单臂操作与语言条件学习。 | [官网与下载](https://rail-berkeley.github.io/bridgedata/) |
| <a id="droid-data"></a>[DROID](embodiments/arms.md#droid) | 真实 Franka 操作、多地点多任务、多视角。 | [原始数据与 RLDS 下载指南](https://droid-dataset.github.io/droid/the-droid-dataset) |
| [RoboMIND](conference-papers.md#conf-robomind) | 多本体遥操作示范，含多视角、机器人状态及语言。 | [官方 Hugging Face 数据](https://huggingface.co/datasets/x-humanoid-robomind/RoboMIND)（需登录并接受访问条款） |
| [AgiBot World](embodiments/arms.md#agibot-world) | 多任务真机操作。Alpha 是 Beta 的精选子集。 | [Alpha](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha) · [Beta](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Beta)（均需登录并接受访问条款） |
| [UMI](embodiments/arms.md#umi) | 手持平行夹爪采集的操作示范。 | [项目与数据入口](https://real.stanford.edu/umi/) |
| [DexUMI](embodiments/hands.md#dexumi) | 面向多指机器人手的人手示范和迁移数据。 | [作者数据](https://huggingface.co/datasets/real-stanford/DexUMI) |
| [DexGraspNet](embodiments/hands.md#dexgraspnet) | 大规模模拟多指抓取姿态。 | [数据与说明](https://pku-epic.github.io/DexGraspNet/) |
| <a id="dexgraspnet2-data"></a>[DexGraspNet 2.0](conference-papers.md#conf-dexgraspnet2) | 杂乱场景的仿真多指抓取数据与检查点。 | [作者数据与权重](https://huggingface.co/datasets/lhrlhr/DexGraspNet2.0) · [代码](https://github.com/PKU-EPIC/DexGraspNet2) |
| <a id="libero-data"></a>[LIBERO](embodiments/arms.md#libero) | 仿真机械臂任务与示范，常用于 VLA 策略对比。 | [原项目](https://github.com/Lifelong-Robot-Learning/LIBERO) · [LeRobot 转换版](https://huggingface.co/datasets/lerobot/libero) · [OpenVLA 修改版 RLDS](https://huggingface.co/datasets/openvla/modified_libero_rlds) |
| <a id="robotwin-data"></a>[RoboTwin 2.0](embodiments/arms.md#robotwin) | 双臂仿真任务、随机化和示范。 | [作者数据](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0) · [LingBot-VA 清洗与增强版](https://huggingface.co/datasets/robbyant/robotwin-clean-and-aug-lerobot) |
| [RoboCerebra](conference-papers.md#conf-robocerebra) | 双臂长时程操作及子任务评估。 | [LeRobot 数据](https://huggingface.co/datasets/lerobot/robocerebra_unified) |
| <a id="aloha-data"></a>[ALOHA Sim Transfer Cube](embodiments/arms.md#act) | 双臂仿真移交方块，人类示范基线。 | [LeRobot 数据](https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human) |
| <a id="pusht-data"></a>[PushT](embodiments/arms.md#diffusion-policy) | 平面推物仿真示范，常用于测试模仿学习。 | [LeRobot 数据](https://huggingface.co/datasets/lerobot/pusht) |
| [AerialVLN](embodiments/uavs.md#aerialvln) | 仿真城市航迹与语言指令。 | [官方数据说明](https://github.com/AirVLN/AirVLN) |
| <a id="traveluav-data"></a>[TravelUAV](embodiments/uavs.md#traveluav) | 空中语言导航轨迹、环境和验证划分。 | [数据](https://huggingface.co/datasets/wangxiangyu0814/TravelUAV) · [环境](https://huggingface.co/datasets/wangxiangyu0814/TravelUAV_env) |
| <a id="citynav-data"></a>[CityNav](conference-papers.md#conf-citynav) | 基于现实地理场景的语言目标导航数据。 | [官方代码与下载](https://github.com/water-cookie/citynav) |
| [LIBERO-CF64k](papers/wam.md#openwam) | OpenWAM 发布的 LIBERO 反事实动作与视频数据，用于逆动力学研究。 | [作者数据](https://huggingface.co/datasets/OpenWAM-Stanford/LIBERO-CF64k) |

<a id="policy-evaluation"></a>

## 机器人策略评测 / Robot Policy Evaluation

| 对象 | 基准 | 评测重点 |
| --- | --- | --- |
| 无人机 | [AerialVLN](embodiments/uavs.md#aerialvln) · [TravelUAV](embodiments/uavs.md#traveluav) · [AIR-VLA](embodiments/uavs.md#air-vla) | 前两项评估语言导航，AIR-VLA 面向空中操作。 |
| 单臂与长时程操作 | [LIBERO](embodiments/arms.md#libero) · [CALVIN](https://arxiv.org/abs/2112.03227) | LIBERO 按任务套件考察迁移与泛化，CALVIN 考察连续完成多条语言指令。 |
| 语言条件操作与推理 | <a id="vlabench"></a>[VLABench](https://arxiv.org/abs/2412.18194) · [代码](https://github.com/OpenMOSS/VLABench) | 评估多步推理和语言条件操作，并提供自动生成的训练数据。 |
| 双臂操作 | [RoboTwin 2.0](embodiments/arms.md#robotwin) · [RoboCerebra](conference-papers.md#conf-robocerebra) | 双臂协同、环境随机化与多步骤任务。 |
| 家庭操作 | <a id="robocasa-bench"></a>[RoboCasa](https://robocasa.ai/) · [Cosmos Policy 对应数据](https://huggingface.co/datasets/nvidia/RoboCasa-Cosmos-Policy) | 仿真厨房任务。复现 Cosmos Policy 时使用作者列出的 RoboCasa 版本和任务选集。 |
| 多指手操作 | [DexArt](embodiments/hands.md#dexart) · [UniDex](embodiments/hands.md#unidex) | 分别关注关节物体操作和跨灵巧手的通用控制。 |

比较结果时至少核对任务套件、训练数据、测试划分和本体设置。导航、单臂抓放与多指手内操作的成功率对应各自的任务定义。[按评测找权重](models.md#benchmark-checkpoints)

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
