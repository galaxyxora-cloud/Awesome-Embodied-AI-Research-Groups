# Data, Benchmarks, and Tools

*数据、基准与工具*

[Back to README](README.md) · [VLA](papers/vla.md) · [WAM](papers/wam.md) · [Research groups](groups.md) · [Pretrained models and baselines](models.md) · [Conference papers](conference-papers.md)

*[返回目录](README.md) · [VLA](papers/vla.md) · [WAM](papers/wam.md) · [研究团队](groups.md) · [预训练模型与基线](models.md) · [顶会论文](conference-papers.md)*

[Training data](#training-data) · [Robot policy evaluation](#policy-evaluation) · [World model evaluation](#world-model-evaluation) · [Training and deployment tools](#training-tools)

*[训练数据](#training-data) · [机器人策略评测](#policy-evaluation) · [世界模型评测](#world-model-evaluation) · [训练与部署工具](#training-tools)*

<a id="training-data"></a>

## Training Data

*训练数据*

Browse downloads by data role. Real-robot demonstrations support pretraining or fine-tuning. Simulation demonstrations usually accompany a task suite. Record the revision, observation fields, and action coordinates for original or converted datasets.

*按数据角色查找下载入口。真实机器人示范可用于预训练或微调，仿真示范通常配合对应任务套件。使用原始版与转换版时，记录版本、观测字段和动作坐标。*

| Dataset<br><sub>数据集</sub> | Embodiment and role<br><sub>对象与用途</sub> | Download<br><sub>数据入口</sub> |
| --- | --- | --- |
| <a id="oxe-data"></a>[Open X-Embodiment](embodiments/arms.md#open-x) | Real manipulation trajectories across institutions and embodiments, commonly used for generalist pretraining.<br><sub>多机构、多本体真实操作轨迹，常用于通用策略预训练。</sub> | [Project and data documentation](https://robotics-transformer-x.github.io/)<br><sub>[项目与数据说明](https://robotics-transformer-x.github.io/)</sub> |
| [BridgeData V2](embodiments/arms.md#bridge) | Single-arm manipulation across scenes and language-conditioned learning.<br><sub>多场景单臂操作与语言条件学习。</sub> | [Official site and download](https://rail-berkeley.github.io/bridgedata/)<br><sub>[官网与下载](https://rail-berkeley.github.io/bridgedata/)</sub> |
| <a id="droid-data"></a>[DROID](embodiments/arms.md#droid) | Real Franka manipulation across locations, tasks, and views.<br><sub>真实 Franka 操作、多地点多任务、多视角。</sub> | [Original data and RLDS download guide](https://droid-dataset.github.io/droid/the-droid-dataset)<br><sub>[原始数据与 RLDS 下载指南](https://droid-dataset.github.io/droid/the-droid-dataset)</sub> |
| [RoboMIND](conference-papers.md#conf-robomind) | Multi-embodiment teleoperation demonstrations with multiple views, robot states, and language.<br><sub>多本体遥操作示范，含多视角、机器人状态及语言。</sub> | [Official Hugging Face dataset](https://huggingface.co/datasets/x-humanoid-robomind/RoboMIND) · Sign in and accept the access terms.<br><sub>[官方 Hugging Face 数据](https://huggingface.co/datasets/x-humanoid-robomind/RoboMIND)（需登录并接受访问条款）</sub> |
| [AgiBot World](embodiments/arms.md#agibot-world) | Multi-task real-robot manipulation. Alpha is a curated subset of Beta.<br><sub>多任务真机操作。Alpha 是 Beta 的精选子集。</sub> | [Alpha](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha) · [Beta](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Beta) · Both require sign-in and acceptance of the access terms.<br><sub>[Alpha](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha) · [Beta](https://huggingface.co/datasets/agibot-world/AgiBotWorld-Beta)（均需登录并接受访问条款）</sub> |
| [UMI](embodiments/arms.md#umi) | Manipulation demonstrations recorded with a handheld parallel gripper.<br><sub>手持平行夹爪采集的操作示范。</sub> | [Project and dataset](https://real.stanford.edu/umi/)<br><sub>[项目与数据入口](https://real.stanford.edu/umi/)</sub> |
| [DexUMI](embodiments/hands.md#dexumi) | Human-hand demonstrations and transfer data for multi-finger robotic hands.<br><sub>面向多指机器人手的人手示范和迁移数据。</sub> | [Author dataset](https://huggingface.co/datasets/real-stanford/DexUMI)<br><sub>[作者数据](https://huggingface.co/datasets/real-stanford/DexUMI)</sub> |
| [DexGraspNet](embodiments/hands.md#dexgraspnet) | Large-scale simulated multi-finger grasp poses.<br><sub>大规模模拟多指抓取姿态。</sub> | [Data and documentation](https://pku-epic.github.io/DexGraspNet/)<br><sub>[数据与说明](https://pku-epic.github.io/DexGraspNet/)</sub> |
| <a id="dexgraspnet2-data"></a>[DexGraspNet 2.0](conference-papers.md#conf-dexgraspnet2) | Simulated multi-finger grasps and checkpoints for cluttered scenes.<br><sub>杂乱场景的仿真多指抓取数据与检查点。</sub> | [Author data and checkpoints](https://huggingface.co/datasets/lhrlhr/DexGraspNet2.0) · [Code](https://github.com/PKU-EPIC/DexGraspNet2)<br><sub>[作者数据与权重](https://huggingface.co/datasets/lhrlhr/DexGraspNet2.0) · [代码](https://github.com/PKU-EPIC/DexGraspNet2)</sub> |
| <a id="libero-data"></a>[LIBERO](embodiments/arms.md#libero) | Simulated arm tasks and demonstrations, commonly used to compare VLA policies.<br><sub>仿真机械臂任务与示范，常用于 VLA 策略对比。</sub> | [Original project](https://github.com/Lifelong-Robot-Learning/LIBERO) · [LeRobot conversion](https://huggingface.co/datasets/lerobot/libero) · [OpenVLA modified RLDS](https://huggingface.co/datasets/openvla/modified_libero_rlds)<br><sub>[原项目](https://github.com/Lifelong-Robot-Learning/LIBERO) · [LeRobot 转换版](https://huggingface.co/datasets/lerobot/libero) · [OpenVLA 修改版 RLDS](https://huggingface.co/datasets/openvla/modified_libero_rlds)</sub> |
| <a id="robotwin-data"></a>[RoboTwin 2.0](embodiments/arms.md#robotwin) | Simulated bimanual tasks, randomization, and demonstrations.<br><sub>双臂仿真任务、随机化和示范。</sub> | [Author dataset](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0) · [LingBot-VA cleaned and augmented data](https://huggingface.co/datasets/robbyant/robotwin-clean-and-aug-lerobot)<br><sub>[作者数据](https://huggingface.co/datasets/TianxingChen/RoboTwin2.0) · [LingBot-VA 清洗与增强版](https://huggingface.co/datasets/robbyant/robotwin-clean-and-aug-lerobot)</sub> |
| [RoboCerebra](conference-papers.md#conf-robocerebra) | Long-horizon bimanual manipulation and subtask evaluation.<br><sub>双臂长时程操作及子任务评估。</sub> | [LeRobot dataset](https://huggingface.co/datasets/lerobot/robocerebra_unified)<br><sub>[LeRobot 数据](https://huggingface.co/datasets/lerobot/robocerebra_unified)</sub> |
| <a id="aloha-data"></a>[ALOHA Sim Transfer Cube](embodiments/arms.md#act) | Human demonstrations for a simulated bimanual cube transfer.<br><sub>双臂仿真移交方块，人类示范基线。</sub> | [LeRobot dataset](https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human)<br><sub>[LeRobot 数据](https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human)</sub> |
| <a id="pusht-data"></a>[PushT](embodiments/arms.md#diffusion-policy) | Simulated examples of planar pushing, commonly used to benchmark imitation learning.<br><sub>平面推物仿真示范，常用于测试模仿学习。</sub> | [LeRobot dataset](https://huggingface.co/datasets/lerobot/pusht)<br><sub>[LeRobot 数据](https://huggingface.co/datasets/lerobot/pusht)</sub> |
| [AerialVLN](embodiments/uavs.md#aerialvln) | Flight paths and language instructions in simulated cities.<br><sub>仿真城市航迹与语言指令。</sub> | [Official data documentation](https://github.com/AirVLN/AirVLN)<br><sub>[官方数据说明](https://github.com/AirVLN/AirVLN)</sub> |
| <a id="traveluav-data"></a>[TravelUAV](embodiments/uavs.md#traveluav) | Aerial language-navigation trajectories, environments, and validation splits.<br><sub>空中语言导航轨迹、环境和验证划分。</sub> | [Data](https://huggingface.co/datasets/wangxiangyu0814/TravelUAV) · [Environment](https://huggingface.co/datasets/wangxiangyu0814/TravelUAV_env)<br><sub>[数据](https://huggingface.co/datasets/wangxiangyu0814/TravelUAV) · [环境](https://huggingface.co/datasets/wangxiangyu0814/TravelUAV_env)</sub> |
| <a id="citynav-data"></a>[CityNav](conference-papers.md#conf-citynav) | Language-goal navigation data based on real geographic scenes.<br><sub>基于现实地理场景的语言目标导航数据。</sub> | [Official code and downloads](https://github.com/water-cookie/citynav)<br><sub>[官方代码与下载](https://github.com/water-cookie/citynav)</sub> |
| [LIBERO-CF64k](papers/wam.md#openwam) | OpenWAM's counterfactual LIBERO actions and videos for inverse-dynamics research.<br><sub>OpenWAM 发布的 LIBERO 反事实动作与视频数据，用于逆动力学研究。</sub> | [Author dataset](https://huggingface.co/datasets/OpenWAM-Stanford/LIBERO-CF64k)<br><sub>[作者数据](https://huggingface.co/datasets/OpenWAM-Stanford/LIBERO-CF64k)</sub> |

<a id="policy-evaluation"></a>

## Robot Policy Evaluation

*机器人策略评测*

| Embodiment or task<br><sub>对象</sub> | Benchmark<br><sub>基准</sub> | Evaluation focus<br><sub>评测重点</sub> |
| --- | --- | --- |
| UAVs<br><sub>无人机</sub> | [AerialVLN](embodiments/uavs.md#aerialvln) · [TravelUAV](embodiments/uavs.md#traveluav) · [AIR-VLA](embodiments/uavs.md#air-vla) | AerialVLN and TravelUAV evaluate language-guided navigation. AIR-VLA evaluates aerial manipulation.<br><sub>前两项评估语言导航，AIR-VLA 面向空中操作。</sub> |
| Single-arm and long-horizon manipulation<br><sub>单臂与长时程操作</sub> | [LIBERO](embodiments/arms.md#libero) · [CALVIN](https://arxiv.org/abs/2112.03227) | LIBERO organizes transfer and generalization by task suite. CALVIN evaluates sequences of language instructions.<br><sub>LIBERO 按任务套件考察迁移与泛化，CALVIN 考察连续完成多条语言指令。</sub> |
| Language-conditioned manipulation and reasoning<br><sub>语言条件操作与推理</sub> | <a id="vlabench"></a>[VLABench](https://arxiv.org/abs/2412.18194) · [Code](https://github.com/OpenMOSS/VLABench)<br><sub>[VLABench](https://arxiv.org/abs/2412.18194) · [代码](https://github.com/OpenMOSS/VLABench)</sub> | Evaluates multi-step reasoning and language-conditioned manipulation, with automatically generated training data.<br><sub>评估多步推理和语言条件操作，并提供自动生成的训练数据。</sub> |
| Bimanual manipulation<br><sub>双臂操作</sub> | [RoboTwin 2.0](embodiments/arms.md#robotwin) · [RoboCerebra](conference-papers.md#conf-robocerebra) | Two-arm coordination, environment randomization, and multi-step tasks.<br><sub>双臂协同、环境随机化与多步骤任务。</sub> |
| Household manipulation<br><sub>家庭操作</sub> | <a id="robocasa-bench"></a>[RoboCasa](https://robocasa.ai/) · [Cosmos Policy data](https://huggingface.co/datasets/nvidia/RoboCasa-Cosmos-Policy)<br><sub>[RoboCasa](https://robocasa.ai/) · [Cosmos Policy 对应数据](https://huggingface.co/datasets/nvidia/RoboCasa-Cosmos-Policy)</sub> | Simulated kitchen tasks. Match the RoboCasa release and task subset used by Cosmos Policy.<br><sub>仿真厨房任务。复现 Cosmos Policy 时使用作者列出的 RoboCasa 版本和任务选集。</sub> |
| Multi-finger manipulation<br><sub>多指手操作</sub> | [DexArt](embodiments/hands.md#dexart) · [UniDex](embodiments/hands.md#unidex) | DexArt covers articulated objects. UniDex covers general control across dexterous hands.<br><sub>分别关注关节物体操作和跨灵巧手的通用控制。</sub> |

When comparing results, check the suites, training data, test splits, and robot configurations. Navigation, single-arm pick-and-place, and in-hand manipulation each use their own success criteria. [Checkpoints by benchmark](models.md#benchmark-checkpoints)

*比较结果时至少核对任务套件、训练数据、测试划分和本体设置。导航、单臂抓放与多指手内操作的成功率对应各自的任务定义。[按评测找权重](models.md#benchmark-checkpoints)*

<a id="world-model-evaluation"></a>

## World Model Evaluation

*世界模型评测*

| Resource<br><sub>资源</sub> | Evaluation focus<br><sub>评测重点</sub> |
| --- | --- |
| [WorldArena](https://arxiv.org/abs/2602.08971) · [Project](https://world-arena.ai/)<br><sub>[WorldArena](https://arxiv.org/abs/2602.08971) · [项目](https://world-arena.ai/)</sub> | Measures video perception quality and usefulness for data generation, policy evaluation, and action planning.<br><sub>同时衡量生成视频的感知质量和作为数据生成器、策略评估器、动作规划器的效用。</sub> |
| [Physics-IQ](https://arxiv.org/abs/2501.09038) · [Code](https://github.com/google-deepmind/physics-iq-benchmark)<br><sub>[Physics-IQ](https://arxiv.org/abs/2501.09038) · [代码](https://github.com/google-deepmind/physics-iq-benchmark)</sub> | Uses video continuation to test predictions of physical principles.<br><sub>通过视频续写检查模型对物理规律的预测。</sub> |
| [OpenMOSS WAM leaderboard](https://openmoss.ai/Awesome-WAM/leaderboard/)<br><sub>[OpenMOSS WAM 榜单](https://openmoss.ai/Awesome-WAM/leaderboard/)</sub> | Groups published WAM results by benchmark and links to the papers for experimental settings.<br><sub>按基准查阅公开报告的 WAM 结果，并跳转回论文核对实验设置。</sub> |

<a id="training-tools"></a>

## Training and Deployment Tools

*训练与部署工具*

| Tool<br><sub>工具</sub> | Role<br><sub>作用</sub> |
| --- | --- |
| [LeRobot](https://github.com/huggingface/lerobot) | Robot data collection and formats, policy training, and deployment.<br><sub>机器人数据采集、数据格式、策略训练与部署。</sub> |
| [openpi](https://github.com/Physical-Intelligence/openpi) | Physical Intelligence VLA checkpoints, fine-tuning, and inference interfaces.<br><sub>Physical Intelligence 的 VLA 权重、微调与推理接口。</sub> |
| <a id="easywam"></a>[EasyWAM](https://github.com/OpenMOSS/EasyWAM) | Unified WAM training, fine-tuning, and evaluation.<br><sub>统一的 WAM 训练、微调和评测框架。</sub> |
| [SimpleVLA-RL](https://github.com/PRIME-RL/SimpleVLA-RL) | Reinforcement learning training and evaluation tools for VLAs.<br><sub>面向 VLA 的强化学习训练与评估工具。</sub> |
| [VLA Handbook deployment guide](https://github.com/sou350121/VLA-Handbook/blob/main/deployment/README.md)<br><sub>[VLA Handbook · 部署导航](https://github.com/sou350121/VLA-Handbook/blob/main/deployment/README.md)</sub> | Chinese reading guide to real-robot hardware, observation synchronization, and deployment.<br><sub>真机硬件、观测同步与部署经验的中文阅读入口。</sub> |
