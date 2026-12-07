# Vision–Language–Action / 视觉–语言–动作模型

[返回目录](../README.md) · [世界–动作模型](wam.md) · [研究团队](../groups.md) · [数据与评测](../resources.md) · [顶会论文](../conference-papers.md) · [预训练权重](../models.md)

这一页收录用视觉与语言条件生成机器人动作的代表模型。各项代码与权重的使用条件以对应项目为准。面向无人机和多指手的专门模型见[无人机](../embodiments/uavs.md)和[灵巧手](../embodiments/hands.md)。

[动作表示与生成](#action-design) · [基础模型](#vla-foundations) · [π 系列](#pi-series) · [跨本体](#cross-embodiment-vla) · [训练与执行](#training-and-execution)

<a id="action-design"></a>

## 动作表示与生成

| 设计选择 | 核心问题 | 论文入口 |
| --- | --- | --- |
| 离散动作 token | 如何编码动作序列并用 token 预测来解码？ | [RT-2](#rt-2) · [OpenVLA](#openvla) · [FAST](#fast) |
| 连续动作生成 | 如何用扩散或流匹配直接生成连续动作？ | [Diffusion Policy](../embodiments/arms.md#diffusion-policy) · [RDT-1B](#rdt) · [π₀](#pi0) |
| 潜在动作 | 如何先学习任务相关的动作表示，再解码到具体本体？ | [UniVLA](#univla) |
| 动作分块与闭环执行 | 策略每次生成多少步动作，何时用新观测更新？ | [ACT](../embodiments/arms.md#act) · [OpenVLA-OFT](#openvla-oft) · [RTC](#rtc) |

动作表示、生成方式和执行调度是不同的设计维度。同一策略可以同时使用连续动作、流匹配和动作分块。对照实时性时可以分别记录控制频率、策略推理延迟以及每个动作块实际执行的步数。[VLA Handbook · 动作生成范式](https://github.com/sou350121/VLA-Handbook/blob/main/theory/diffusion-flow/action_representations.md)

<a id="vla-foundations"></a>

## 从机器人 Transformer 到开放基础策略

| 论文 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="rt-1"></a>[RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817) | 2022 预印本 | 以真实机器人示范训练语言条件机械臂策略，将动作离散为 token。 | [项目](https://robotics-transformer1.github.io/) |
| <a id="rt-2"></a>[RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://proceedings.mlr.press/v229/zitkovich23a.html) | CoRL 2023 | 将机器人动作作为文本 token，与视觉语言数据一起训练。 | [项目](https://robotics-transformer2.github.io/) |
| <a id="octo"></a>[Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) | 2024 预印本 | 基于 Open X-Embodiment 训练，可用语言指令或目标图像调节的通用策略。 | [项目](https://octo-models.github.io/) · [代码](https://github.com/octo-models/octo) |
| <a id="openvla"></a>[OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) | 2024 预印本 | 用大型多机器人数据训练视觉语言模型生成离散机械臂动作。 | [项目](https://openvla.github.io/) · [代码](https://github.com/openvla/openvla) |
| <a id="openvla-oft"></a>[Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](https://arxiv.org/abs/2502.19645) | 2025 预印本 | 以并行解码、动作分块与连续动作表示研究 OpenVLA 的微调及推理。 | [代码](https://github.com/moojink/openvla-oft) |

<a id="pi-series"></a>

## π 系列与连续动作

| 论文 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="pi0"></a>[π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) | 2024 预印本 | 用 flow matching 生成连续动作块，覆盖不同的机械臂配置。 | [项目](https://www.pi.website/blog/pi0) · [openpi](https://github.com/Physical-Intelligence/openpi) |
| <a id="fast"></a>[FAST: Efficient Action Tokenization for Vision-Language-Action Models](https://arxiv.org/abs/2501.09747) | 2025 预印本 | 用离散余弦变换压缩机器人动作序列，得到适于自回归训练的动作 token。 | [openpi](https://github.com/Physical-Intelligence/openpi) |
| [π₀.₅: A Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054) | 2025 预印本 | 结合多种训练数据与分层动作决策，考察家庭环境中的开放世界泛化。 | [openpi](https://github.com/Physical-Intelligence/openpi) |
| [π₀.₇: A Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | 2026 预印本 | 使用文本和图像等控制条件引导通用机器人策略。 | [项目](https://www.pi.website/blog/pi07) |
| <a id="rdt"></a>[RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation](https://arxiv.org/abs/2410.07864) | 2024 预印本 | 为双臂操作设计扩散基础策略与跨机器人动作表示。 | [项目](https://rdt-robotics.github.io/rdt-robotics/) · [代码](https://github.com/thu-ml/RoboticsDiffusionTransformer) |

<a id="cross-embodiment-vla"></a>

## 跨本体、轻量化与通用操作

| 论文或项目 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="gemini"></a>[Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020) | 2025 技术报告 | Gemini Robotics VLA 与具身推理模型，用于操作与跨本体实验。 | [Gemini Robotics 2 官方发布](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) |
| <a id="groot"></a>[GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734) | 2025 技术报告 | 面向人形机器人的视觉语言推理与连续动作生成。 | [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) |
| <a id="smolvla"></a>[SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics](https://arxiv.org/abs/2506.01844) | 2025 预印本 | 使用 LeRobot 社区数据训练轻量 VLA，支持消费级机器人实验。 | [LeRobot](https://github.com/huggingface/lerobot) |
| <a id="univla"></a>[UniVLA: Learning to Act Anywhere with Task-centric Latent Actions](https://arxiv.org/abs/2505.06111) | 2025 预印本 | 从视频学习任务相关的潜在动作，并将其转为具体本体动作。 | [代码](https://github.com/OpenDriveLab/UniVLA) |
| <a id="spatialvla"></a>[SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Model](https://arxiv.org/abs/2501.15830) | 2025 预印本 | 在视觉表示与动作 token 中显式引入三维空间信息。 | [项目](https://spatialvla.github.io/) |
| <a id="molmoact"></a>[MolmoAct: Action Reasoning Models that can Reason in Space](https://arxiv.org/abs/2508.07917) | 2025 预印本 | 对单臂操作中的深度与动作轨迹进行空间推理。 | [Ai2 项目](https://allenai.org/blog/molmoact) |
| <a id="qwen-vla"></a>[Qwen-VLA](https://github.com/QwenLM/Qwen-VLA) | 官方项目 | 项目提供视觉语言动作模型及相关训练与部署资源。 | [官方仓库](https://github.com/QwenLM/Qwen-VLA) |

<a id="training-and-execution"></a>

## 训练与执行

| 论文 | 来源版本 | 研究内容 |
| --- | --- | --- |
| <a id="knowledge-insulation"></a>[Knowledge Insulating Vision-Language-Action Models: Train Fast, Run Fast, Generalize Better](https://arxiv.org/abs/2505.23705) | 2025 预印本 | 隔离连续动作专家传回视觉语言骨干的梯度，研究语义知识迁移与训练动态。 |
| <a id="recap"></a>[π₀.₆* · A VLA That Learns From Experience](https://arxiv.org/abs/2511.14759) | 2025 预印本 | RECAP 使用优势条件化，把示范、策略执行经验和专家纠正用于强化学习。 |
| <a id="rtc"></a>[RTC · Real-Time Execution of Action Chunking Flow Policies](https://arxiv.org/abs/2506.07339) | 2025 预印本 | 执行当前动作块期间异步推理下一块，并对可能重叠的动作进行衔接。 |

延伸阅读 [VLA Handbook · 真机部署导航](https://github.com/sou350121/VLA-Handbook/blob/main/deployment/README.md) · [本项目的训练与部署工具](../resources.md#training-tools)。
