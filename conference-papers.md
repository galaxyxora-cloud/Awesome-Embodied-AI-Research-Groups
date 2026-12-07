# Conference Papers 2024–2026 / 近三年顶会论文

[返回目录](README.md) · [在线筛选](https://galaxyxora-cloud.github.io/Awesome-Embodied-AI-Research-Groups/) · [上游自动收录](auto-papers.md) · [研究团队](groups.md) · [预训练权重与基线](models.md) · [数据与基准](resources.md)

本页精选 2024、2025、2026 三个会议年份中与具身智能直接相关的正式论文。每条给出**所属方向、所解决的问题和会议来源**。CoRL 等会议按会议举办年份归档，论文集出版年可能更晚。论文链接指向正式论文集、会议页面或作者发布页，PaperNotes 提供中文导读与分类浏览。

[按方向跳转](#conference-directions) · [PaperNotes 分类](#papernotes-categories) · [2026](#year-2026) · [2025](#year-2025) · [2024](#year-2024)

<a id="conference-directions"></a>

## 按方向跳转 / Browse by Research Direction

| 研究方向 | 2026 | 2025 | 2024 |
| --- | --- | --- | --- |
| VLA 与机械臂／通用策略 | [2026](#y2026-vla) | [2025](#y2025-vla) | [2024](#y2024-vla) |
| WAM 与机器人世界模型 | [2026](#y2026-wam) | [2025](#y2025-wam) | [2024](#y2024-wam) |
| 无人机与空中操作 | [2026](#y2026-uav) | [2025](#y2025-uav) | [2024](#y2024-uav) |
| 灵巧手与多指操作 | [2026](#y2026-hand) | [2025](#y2025-hand) | [2024](#y2024-hand) |
| 数据集与评测 | [2026](#y2026-data) | [2025](#y2025-data) | [2024](#y2024-data) |

<a id="papernotes-categories"></a>

## PaperNotes 分类 / Browse PaperNotes

| 年份 | 机器人／具身智能 | 多模态 VLM | 视频生成 |
| --- | --- | --- | --- |
| 2026 | [NeurIPS](https://papernotes.org/NeurIPS2026/robotics/) · [ECCV](https://papernotes.org/ECCV2026/robotics/) · [CVPR](https://papernotes.org/CVPR2026/robotics/) · [ICLR](https://papernotes.org/ICLR2026/robotics/) · [ICML](https://papernotes.org/ICML2026/robotics/) | [NeurIPS](https://papernotes.org/NeurIPS2026/multimodal_vlm/) · [ECCV](https://papernotes.org/ECCV2026/multimodal_vlm/) | [NeurIPS](https://papernotes.org/NeurIPS2026/video_generation/) · [ECCV](https://papernotes.org/ECCV2026/video_generation/) |
| 2025 | [NeurIPS](https://papernotes.org/NeurIPS2025/robotics/) · [ICCV](https://papernotes.org/ICCV2025/robotics/) · [CVPR](https://papernotes.org/CVPR2025/robotics/) · [ICML](https://papernotes.org/ICML2025/robotics/) | [NeurIPS](https://papernotes.org/NeurIPS2025/multimodal_vlm/) · [ICCV](https://papernotes.org/ICCV2025/multimodal_vlm/) | [NeurIPS](https://papernotes.org/NeurIPS2025/video_generation/) · [ICCV](https://papernotes.org/ICCV2025/video_generation/) |
| 2024 | [ECCV](https://papernotes.org/ECCV2024/robotics/) | [ECCV](https://papernotes.org/ECCV2024/multimodal_vlm/) | [ECCV](https://papernotes.org/ECCV2024/video_generation/) |
机器人专业会议可直接查阅 [RSS 2026](https://roboticsproceedings.org/rss22/) · [RSS 2025](https://roboticsproceedings.org/rss21/) · [RSS 2024](https://roboticsproceedings.org/rss20/) · [CoRL 2025](https://proceedings.mlr.press/v305/) · [CoRL 2024](https://proceedings.mlr.press/v270/)。


<a id="year-2026"></a>

## 2026

[返回方向导航](#conference-directions) · [数据下载](resources.md#training-data) · [按评测找权重](models.md#benchmark-checkpoints)

<a id="y2026-vla"></a>

### VLA 与机械臂／通用策略

| 论文 | 会议（2026） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-simplevla"></a>[SimpleVLA-RL](https://proceedings.iclr.cc/paper_files/paper/2026/hash/cbfbcb4da14235bd69b134070898ae9d-Abstract-Conference.html) | ICLR | 强化学习后训练 · 研究用环境交互改进语言条件操作策略。 | [训练工具](resources.md#training-tools) |
| <a id="conf-x-vla"></a>[X-VLA](https://proceedings.iclr.cc/paper_files/paper/2026/hash/630d293833e09e1ecd892a898a20b074-Abstract-Conference.html) | ICLR | 跨本体 VLA · 用可学习的软提示适配不同机器人的输入与动作。 | [作者项目](https://thu-air-dream.github.io/X-VLA/) · [基础权重](https://huggingface.co/lerobot/xvla-base) |
| <a id="conf-guidedvla"></a>[GuidedVLA](https://roboticsproceedings.org/rss22/p084.html) | RSS | 动作注意力 · 通过任务相关的视觉因素引导动作生成。 | [VLA 动作设计](papers/vla.md#action-design) |

<a id="y2026-wam"></a>

### WAM 与机器人世界模型

| 论文 | 会议（2026） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-motus"></a>[Motus](https://openaccess.thecvf.com/content/CVPR2026/papers/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.pdf) | CVPR | 多模态联合建模 · 统一组织视频、动作和不同推理模式。 | [WAM 条目](papers/wam.md#motus) |
| <a id="conf-dreamdojo"></a>[DreamDojo](https://proceedings.mlr.press/v306/gao26q.html) | ICML | 机器人世界模型 · 从第一视角人类视频学习动作条件预测。 | [WAM 条目](papers/wam.md#dreamdojo) |
| <a id="conf-cosmospolicy"></a>[Cosmos Policy](https://proceedings.iclr.cc/paper_files/paper/2026/hash/748becc400a57c0e31cfe6a2e7951467-Abstract-Conference.html) | ICLR | 视频骨干后训练 · 用统一表示预测动作、未来状态和价值。 | [权重与组件](models.md#world-model-checkpoints) |
| <a id="conf-lingbot-va"></a>[LingBot-VA · Causal World Modeling for Robot Control](https://roboticsproceedings.org/rss22/p016.html) | RSS | 联合 WAM · 因果视频–动作生成与机器人控制。 | [WAM 条目](papers/wam.md#lingbot-va) · [权重](models.md#foundation-checkpoints) |

<a id="y2026-uav"></a>

### 无人机与空中操作

| 论文 | 会议（2026） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-air-vla"></a>[AIR-VLA](https://proceedings.mlr.press/v306/sun26an.html) | ICML | 空中操作 · 浮动飞行本体与机械臂的协同控制。 | [无人机条目](embodiments/uavs.md#air-vla) |
| <a id="conf-huge-bench"></a>[HUGE-Bench](https://eccv.ecva.net/virtual/2026/poster/4630) | ECCV | 空中 VLA 评测 · 面向无人机的高层视觉、语言与动作任务。 | [中文导读](https://papernotes.org/ECCV2026/robotics/huge-bench_a_benchmark_for_high-level_uav_vision-language-action_tasks/) |
| <a id="conf-parse-search-confirmation"></a>[Parse, Search, and Confirmation](https://openaccess.thecvf.com/content/CVPR2026/html/Qi_Parse_Search_and_Confirmation_Training-Free_Aerial_Vision-and-Dialog_Navigation_with_Chain-of-Thought_CVPR_2026_paper.html) | CVPR | 空中视觉对话导航 · 根据语言与空间记忆定位并确认目标。 | [CVPR 中文分类](https://papernotes.org/CVPR2026/robotics/) |
| <a id="conf-d-nav"></a>[D-Nav](https://roboticsproceedings.org/rss22/p065.html) | RSS | 飞行控制 · 动态无人机导航与运动感知。 | [无人机索引](embodiments/uavs.md) |

<a id="y2026-hand"></a>

### 灵巧手与多指操作

| 论文 | 会议（2026） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-cross-hand"></a>[Cross-Hand Latent Representation for Vision-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2026/papers/Jiang_Cross-Hand_Latent_Representation_for_Vision-Language-Action_Models_CVPR_2026_paper.pdf) | CVPR | 跨手 VLA · 用统一潜在动作表示适配不同多指手。 | [灵巧手条目](embodiments/hands.md#cross-hand-vla) |
| <a id="conf-unidex"></a>[UniDex](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_UniDex_A_Robot_Foundation_Suite_for_Universal_Dexterous_Hand_Control_CVPR_2026_paper.pdf) | CVPR | 人手视频迁移 · 从第一视角示范学习跨手控制。 | [灵巧手条目](embodiments/hands.md#unidex) · [权重](https://huggingface.co/UniDex-ai/UniDex) |

<a id="y2026-data"></a>

### 数据集与评测

| 论文 | 会议（2026） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-vla-arena"></a>[VLA-Arena](https://proceedings.mlr.press/v306/zhang26cp.html) | ICML | 仿真评测 · 按多个任务能力考察 VLA 策略。 | [策略评测](resources.md#policy-evaluation) |

<a id="year-2025"></a>

## 2025

[返回方向导航](#conference-directions) · [数据下载](resources.md#training-data) · [按评测找权重](models.md#benchmark-checkpoints)

<a id="y2025-vla"></a>

### VLA 与机械臂／通用策略

| 论文 | 会议（2025） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-rdt"></a>[RDT-1B](https://proceedings.iclr.cc/paper_files/paper/2025/hash/49f80e4d2471ad4f2edf4f5f1ab62339-Abstract-Conference.html) | ICLR | 双臂操作 · 扩散动作生成与跨机器人动作表示。 | [VLA 条目](papers/vla.md#rdt) · [权重](https://huggingface.co/robotics-diffusion-transformer/rdt-1b) |
| <a id="conf-spatialvla"></a>[SpatialVLA](https://roboticsproceedings.org/rss21/p011.html) | RSS | 空间表征 · 将三维空间信息纳入视觉与动作编码。 | [VLA 条目](papers/vla.md#spatialvla) |
| <a id="conf-univla"></a>[UniVLA](https://roboticsproceedings.org/rss21/p014.html) | RSS | 跨本体操作 · 任务相关的潜在动作表示与本体解码。 | [VLA 条目](papers/vla.md#univla) |
| <a id="conf-openvla-oft"></a>[OpenVLA-OFT](https://roboticsproceedings.org/rss21/p017.html) | RSS | 推理与微调 · 连续动作、动作分块和并行解码。 | [VLA 条目](papers/vla.md#openvla-oft) · [复现权重](models.md#benchmark-checkpoints) |
| <a id="conf-cogvla"></a>[CogVLA](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c9028f7874df04843e7bf435ee4cd3c3-Abstract-Conference.html) | NeurIPS | 指令条件计算 · 将路由与稀疏化用于 VLA 推理。 | [NeurIPS 中文分类](https://papernotes.org/NeurIPS2025/robotics/) |

<a id="y2025-wam"></a>

### WAM 与机器人世界模型

| 论文 | 会议（2025） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-vpp"></a>[Video Prediction Policy](https://proceedings.mlr.press/v267/hu25g.html) | ICML | 视频预测与策略 · 使用预测视觉表征生成机器人动作。 | [WAM 条目](papers/wam.md#vpp) |

<a id="y2025-uav"></a>

### 无人机与空中操作

| 论文 | 会议（2025） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-traveluav"></a>[TravelUAV](https://proceedings.iclr.cc/paper_files/paper/2025/hash/15ce8e7afe5ee95bad56e3b9be28d3d1-Abstract-Conference.html) | ICLR | 空中 VLN · 仿真环境、语言指令和航迹评测。 | [无人机条目](embodiments/uavs.md#traveluav) · [数据](resources.md#traveluav-data) |
| <a id="conf-citynav"></a>[CityNav](https://openaccess.thecvf.com/content/ICCV2025/html/Lee_CityNav_A_Large-Scale_Dataset_for_Real-World_Aerial_Navigation_ICCV_2025_paper.html) | ICCV | 空中语言目标导航 · 真实地理场景、目标描述和导航基线。 | [数据](resources.md#citynav-data) · [基线](models.md#benchmark-checkpoints) |
| <a id="conf-flying-hand"></a>[Flying Hand](https://roboticsproceedings.org/rss21/p130.html) | RSS | 空中操作 · 以末端执行器为中心的遥操作和策略学习。 | [无人机索引](embodiments/uavs.md#air-vla) |

<a id="y2025-hand"></a>

### 灵巧手与多指操作

| 论文 | 会议（2025） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-dexumi"></a>[DexUMI](https://proceedings.mlr.press/v305/xu25b.html) | CoRL | 人手示范迁移 · 用人手作为采集接口训练多指机器人手。 | [灵巧手条目](embodiments/hands.md#dexumi) · [数据](https://huggingface.co/datasets/real-stanford/DexUMI) |
| <a id="conf-dexflywheel"></a>[DexFlyWheel](https://proceedings.neurips.cc/paper_files/paper/2025/hash/066c5542795287822f4f076cf330e5a2-Abstract-Conference.html) | NeurIPS | 灵巧操作数据 · 将策略学习与数据生成迭代结合。 | [灵巧手索引](embodiments/hands.md) |

<a id="y2025-data"></a>

### 数据集与评测

| 论文 | 会议（2025） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-vlabench"></a>[VLABench](https://openaccess.thecvf.com/content/ICCV2025/papers/Zhang_VLABench_A_Large-Scale_Benchmark_for_Language-Conditioned_Robotics_Manipulation_with_Long-Horizon_ICCV_2025_paper.pdf) | ICCV | 语言条件操作评测 · 强调长时程任务和多步推理。 | [评测与代码](resources.md#vlabench) |
| <a id="conf-robomind"></a>[RoboMIND](https://roboticsproceedings.org/rss21/p152.html) | RSS | 多本体真实示范 · 配套机器人操作训练数据。 | [训练数据](resources.md#training-data) |
| <a id="conf-robocerebra"></a>[RoboCerebra](https://proceedings.neurips.cc/paper_files/paper/2025/hash/aed3899aa23ae06868aeb2e2a856485d-Abstract-Datasets_and_Benchmarks_Track.html) | NeurIPS Datasets & Benchmarks | 长时程操作评测 · 按子任务诊断多步骤双臂操作。 | [数据下载](https://huggingface.co/datasets/lerobot/robocerebra_unified) |

<a id="year-2024"></a>

## 2024

[返回方向导航](#conference-directions) · [数据下载](resources.md#training-data) · [按评测找权重](models.md#benchmark-checkpoints)

<a id="y2024-vla"></a>

### VLA 与机械臂／通用策略

| 论文 | 会议（2024） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-openvla"></a>[OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) | CoRL | 通用机械臂 VLA · 以多机器人轨迹训练离散动作策略。 | [VLA 条目](papers/vla.md#openvla) · [基础权重](models.md#foundation-checkpoints) |
| <a id="conf-hpt"></a>[Heterogeneous Pre-trained Transformers](https://papers.nips.cc/paper_files/paper/2024/hash/e0f393e7980a24fd12fa6f15adfa25fb-Abstract-Conference.html) | NeurIPS | 跨本体预训练 · 对异构机器人数据训练共享的本体感知与视觉策略表征。 | [作者代码](https://github.com/liruiw/hpt) |
| <a id="conf-octo"></a>[Octo](https://roboticsproceedings.org/rss20/p090.html) | RSS | 多本体通用策略 · 支持语言或目标图像作为条件。 | [VLA 条目](papers/vla.md#octo) · [基础权重](models.md#foundation-checkpoints) |

<a id="y2024-wam"></a>

### WAM 与机器人世界模型

| 论文 | 会议（2024） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-3d-vla"></a>[3D-VLA](https://proceedings.mlr.press/v235/zhen24a.html) | ICML | 三维生成与动作 · 将目标生成和动作预测纳入同一框架。 | [WAM 条目](papers/wam.md#3d-vla) |
| <a id="conf-prelar"></a>[PreLAR](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/03363.pdf) | ECCV | 世界模型预训练 · 学习潜在动作表示来建模未来。 | [ECCV 中文导读](https://papernotes.org/ECCV2024/llm_pretraining/prelar_world_model_pre-training_with_learnable_action_representation/) |
| <a id="conf-video-language-planning"></a>[Video Language Planning](https://proceedings.iclr.cc/paper_files/paper/2024/hash/848784373188ddf641079524e89e0ac9-Abstract-Conference.html) | ICLR | 语言规划与视频预测 · 把任务规划与未来观察生成结合。 | [WAM 阅读路径](papers/wam.md#cascaded-wam) |
| <a id="conf-dreamitate"></a>[Dreamitate](https://proceedings.mlr.press/v270/liang25b.html) | CoRL | 视频生成用于操作 · 从任务执行视频提取控制信号。 | [WAM 条目](papers/wam.md#dreamitate) |

<a id="y2024-uav"></a>

### 无人机与空中操作

| 论文 | 会议（2024） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-aircrab"></a>[AirCrab](https://arxiv.org/abs/2403.15805) | IROS | 空地两用操作本体 · 集成主动轮与飞行平台，研究飞行、滚动和接触操作。 | [无人机索引](embodiments/uavs.md) |

<a id="y2024-hand"></a>

### 灵巧手与多指操作

| 论文 | 会议（2024） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-dexgraspnet2"></a>[DexGraspNet 2.0](https://proceedings.mlr.press/v270/zhang25j.html) | CoRL | 多指抓取 · 在大规模合成杂乱场景里学习生成式抓取。 | [数据与检查点](resources.md#dexgraspnet2-data) |
| <a id="conf-dexcap"></a>[DexCap](https://roboticsproceedings.org/rss20/p043.html) | RSS | 灵巧数据采集 · 便携动捕用于记录人手操作。 | [灵巧手索引](embodiments/hands.md) |

<a id="y2024-data"></a>

### 数据集与评测

| 论文 | 会议（2024） | 研究定位 | 关联入口 |
| --- | --- | --- | --- |
| <a id="conf-open-x"></a>[Open X-Embodiment](https://is.mpg.de/ei/publications/openx24) | ICRA | 跨本体真机训练数据 · 多机构轨迹与 RT-X 模型。 | [数据入口](resources.md#oxe-data) |
| <a id="conf-droid"></a>[DROID](https://roboticsproceedings.org/rss20/p120.html) | RSS | 真机机械臂规模化采集 · 多地点、多任务轨迹。 | [数据入口](resources.md#droid-data) |
| <a id="conf-umi"></a>[Universal Manipulation Interface](https://roboticsproceedings.org/rss20/p045.html) | RSS | 手持夹爪示范 · 在野外采集可迁移到机械臂的操作轨迹。 | [机械臂条目](embodiments/arms.md#umi) |
