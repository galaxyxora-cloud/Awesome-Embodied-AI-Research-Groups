# Vision–Language–Action Models

*视觉–语言–动作模型*

[Back to README](../README.md) · [World–action models](wam.md) · [Research groups](../groups.md) · [Data and evaluation](../resources.md) · [Conference papers](../conference-papers.md) · [Pretrained checkpoints](../models.md)

*[返回目录](../README.md) · [世界–动作模型](wam.md) · [研究团队](../groups.md) · [数据与评测](../resources.md) · [顶会论文](../conference-papers.md) · [预训练权重](../models.md)*

Representative policies generate robot actions from visual and language inputs. Use the project terms for code and checkpoints. See the [UAV](../embodiments/uavs.md) and [dexterous-hand](../embodiments/hands.md) indexes for specialized models.

*这一页收录用视觉与语言条件生成机器人动作的代表模型。各项代码与权重的使用条件以对应项目为准。面向无人机和多指手的专门模型见[无人机](../embodiments/uavs.md)和[灵巧手](../embodiments/hands.md)。*

[Action representations and generation](#action-design) · [Foundation models](#vla-foundations) · [π series](#pi-series) · [Cross-embodiment](#cross-embodiment-vla) · [Training and execution](#training-and-execution)

*[动作表示与生成](#action-design) · [基础模型](#vla-foundations) · [π 系列](#pi-series) · [跨本体](#cross-embodiment-vla) · [训练与执行](#training-and-execution)*

<a id="action-design"></a>

## Action Representations and Generation

*动作表示与生成*

| Design choice<br><sub>设计选择</sub> | Question<br><sub>核心问题</sub> | Papers<br><sub>论文入口</sub> |
| --- | --- | --- |
| Discrete action tokens<br><sub>离散动作 token</sub> | How are action sequences encoded and decoded by token prediction?<br><sub>如何编码动作序列并用 token 预测来解码？</sub> | [RT-2](#rt-2) · [OpenVLA](#openvla) · [FAST](#fast) |
| Continuous action generation<br><sub>连续动作生成</sub> | How do diffusion and flow matching produce continuous actions?<br><sub>如何用扩散或流匹配直接生成连续动作？</sub> | [Diffusion Policy](../embodiments/arms.md#diffusion-policy) · [RDT-1B](#rdt) · [π₀](#pi0) |
| Latent actions<br><sub>潜在动作</sub> | How can task-centric action representations be learned and decoded for distinct embodiments?<br><sub>如何先学习任务相关的动作表示，再解码到具体本体？</sub> | [UniVLA](#univla) |
| Action chunks and closed-loop execution<br><sub>动作分块与闭环执行</sub> | How many actions does each inference generate, and when does the policy incorporate new observations?<br><sub>策略每次生成多少步动作，何时用新观测更新？</sub> | [ACT](../embodiments/arms.md#act) · [OpenVLA-OFT](#openvla-oft) · [RTC](#rtc) |

Action representation, generation, and execution scheduling are separate design choices. One policy can combine continuous actions, flow matching, and action chunks. For real-time comparisons, record the control frequency, policy latency, and number of executed steps per chunk. [VLA Handbook action generation guide](https://github.com/sou350121/VLA-Handbook/blob/main/theory/diffusion-flow/action_representations.md)

*动作表示、生成方式和执行调度是不同的设计维度。同一策略可以同时使用连续动作、流匹配和动作分块。对照实时性时可以分别记录控制频率、策略推理延迟以及每个动作块实际执行的步数。[VLA Handbook · 动作生成范式](https://github.com/sou350121/VLA-Handbook/blob/main/theory/diffusion-flow/action_representations.md)*

<a id="vla-foundations"></a>

## From Robotics Transformers to Open Foundation Policies

*从机器人 Transformer 到开放基础策略*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> | Project resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="rt-1"></a>[RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817)<br><sub>RT-1：大规模真实机器人控制的 Transformer</sub> | 2022 preprint<br><sub>2022 预印本</sub> | Trains a language-conditioned arm policy from real robot demonstrations with discretized action tokens.<br><sub>以真实机器人示范训练语言条件机械臂策略，将动作离散为 token。</sub> | [Project](https://robotics-transformer1.github.io/)<br><sub>[项目](https://robotics-transformer1.github.io/)</sub> |
| <a id="rt-2"></a>[RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://proceedings.mlr.press/v229/zitkovich23a.html)<br><sub>RT-2：视觉–语言–动作模型将网络知识迁移到机器人控制</sub> | CoRL 2023 | Represents robot actions as text tokens and trains on them alongside vision-language data.<br><sub>将机器人动作作为文本 token，与视觉语言数据一起训练。</sub> | [Project](https://robotics-transformer2.github.io/)<br><sub>[项目](https://robotics-transformer2.github.io/)</sub> |
| <a id="octo"></a>[Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213)<br><sub>Octo：开源通用机器人策略</sub> | 2024 preprint<br><sub>2024 预印本</sub> | A generalist policy trained on Open X-Embodiment and conditioned on language or goal images.<br><sub>基于 Open X-Embodiment 训练，可用语言指令或目标图像调节的通用策略。</sub> | [Project](https://octo-models.github.io/) · [Code](https://github.com/octo-models/octo)<br><sub>[项目](https://octo-models.github.io/) · [代码](https://github.com/octo-models/octo)</sub> |
| <a id="openvla"></a>[OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246)<br><sub>OpenVLA：开源视觉–语言–动作模型</sub> | 2024 preprint<br><sub>2024 预印本</sub> | Trains a vision-language model on large multi-robot datasets to predict discrete robot-arm actions.<br><sub>用大型多机器人数据训练视觉语言模型生成离散机械臂动作。</sub> | [Project](https://openvla.github.io/) · [Code](https://github.com/openvla/openvla)<br><sub>[项目](https://openvla.github.io/) · [代码](https://github.com/openvla/openvla)</sub> |
| <a id="openvla-oft"></a>[Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](https://arxiv.org/abs/2502.19645)<br><sub>视觉–语言–动作模型微调：优化速度与成功率</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Studies OpenVLA fine-tuning and inference with parallel decoding, action chunking, and continuous outputs.<br><sub>以并行解码、动作分块与连续动作表示研究 OpenVLA 的微调及推理。</sub> | [Code](https://github.com/moojink/openvla-oft)<br><sub>[代码](https://github.com/moojink/openvla-oft)</sub> |

<a id="pi-series"></a>

## The π Series and Continuous Actions

*π 系列与连续动作*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> | Project resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="pi0"></a>[π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164)<br><sub>π₀：面向通用机器人控制的视觉–语言–动作流模型</sub> | 2024 preprint<br><sub>2024 预印本</sub> | Generates continuous action chunks with flow matching across robot-arm configurations.<br><sub>用 flow matching 生成连续动作块，覆盖不同的机械臂配置。</sub> | [Project](https://www.pi.website/blog/pi0) · [openpi](https://github.com/Physical-Intelligence/openpi)<br><sub>[项目](https://www.pi.website/blog/pi0) · [openpi](https://github.com/Physical-Intelligence/openpi)</sub> |
| <a id="fast"></a>[FAST: Efficient Action Tokenization for Vision-Language-Action Models](https://arxiv.org/abs/2501.09747)<br><sub>FAST：视觉–语言–动作模型的高效动作分词</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Uses a discrete cosine transform to compress robot action sequences for autoregressive modeling.<br><sub>用离散余弦变换压缩机器人动作序列，得到适于自回归训练的动作 token。</sub> | [openpi](https://github.com/Physical-Intelligence/openpi) |
| [π₀.₅: A Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054)<br><sub>π₀.₅：具备开放世界泛化能力的视觉–语言–动作模型</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Combines heterogeneous data and hierarchical action decisions to study generalization in homes.<br><sub>结合多种训练数据与分层动作决策，考察家庭环境中的开放世界泛化。</sub> | [openpi](https://github.com/Physical-Intelligence/openpi) |
| [π₀.₇: A Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483)<br><sub>π₀.₇：具备涌现能力的可引导通用机器人基础模型</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Steers a generalist policy with conditions such as text and images.<br><sub>使用文本和图像等控制条件引导通用机器人策略。</sub> | [Project](https://www.pi.website/blog/pi07)<br><sub>[项目](https://www.pi.website/blog/pi07)</sub> |
| <a id="rdt"></a>[RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation](https://arxiv.org/abs/2410.07864)<br><sub>RDT-1B：用于双臂操作的扩散基础模型</sub> | 2024 preprint<br><sub>2024 预印本</sub> | Develops a diffusion foundation policy and cross-robot action representation for bimanual manipulation.<br><sub>为双臂操作设计扩散基础策略与跨机器人动作表示。</sub> | [Project](https://rdt-robotics.github.io/rdt-robotics/) · [Code](https://github.com/thu-ml/RoboticsDiffusionTransformer)<br><sub>[项目](https://rdt-robotics.github.io/rdt-robotics/) · [代码](https://github.com/thu-ml/RoboticsDiffusionTransformer)</sub> |

<a id="cross-embodiment-vla"></a>

## Cross-Embodiment, Lightweight, and Generalist Models

*跨本体、轻量化与通用操作*

| Paper or project<br><sub>论文或项目</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> | Project resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="gemini"></a>[Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020)<br><sub>Gemini Robotics：将人工智能引入物理世界</sub> | 2025 technical report<br><sub>2025 技术报告</sub> | Gemini Robotics VLA and embodied reasoning models for manipulation and cross-embodiment experiments.<br><sub>Gemini Robotics VLA 与具身推理模型，用于操作与跨本体实验。</sub> | [Gemini Robotics 2 launch](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)<br><sub>[Gemini Robotics 2 官方发布](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)</sub> |
| <a id="groot"></a>[GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734)<br><sub>GR00T N1：面向通用人形机器人的开放基础模型</sub> | 2025 technical report<br><sub>2025 技术报告</sub> | Vision-language reasoning and continuous action generation for humanoid robots.<br><sub>面向人形机器人的视觉语言推理与连续动作生成。</sub> | [Isaac-GR00T](https://github.com/NVIDIA/Isaac-GR00T) |
| <a id="smolvla"></a>[SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics](https://arxiv.org/abs/2506.01844)<br><sub>SmolVLA：面向低成本高效率机器人的视觉–语言–动作模型</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Trains a lightweight VLA on LeRobot community data for experiments with affordable robots.<br><sub>使用 LeRobot 社区数据训练轻量 VLA，支持消费级机器人实验。</sub> | [LeRobot](https://github.com/huggingface/lerobot) |
| <a id="univla"></a>[UniVLA: Learning to Act Anywhere with Task-centric Latent Actions](https://arxiv.org/abs/2505.06111)<br><sub>UniVLA：学习以任务为中心的潜在动作</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Learns task-centric latent actions from video and decodes them into embodiment-specific controls.<br><sub>从视频学习任务相关的潜在动作，并将其转为具体本体动作。</sub> | [Code](https://github.com/OpenDriveLab/UniVLA)<br><sub>[代码](https://github.com/OpenDriveLab/UniVLA)</sub> |
| <a id="spatialvla"></a>[SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Model](https://arxiv.org/abs/2501.15830)<br><sub>SpatialVLA：探索视觉–语言–动作模型的空间表征</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Introduces explicit 3D spatial information into visual representations and action tokens.<br><sub>在视觉表示与动作 token 中显式引入三维空间信息。</sub> | [Project](https://spatialvla.github.io/)<br><sub>[项目](https://spatialvla.github.io/)</sub> |
| <a id="molmoact"></a>[MolmoAct: Action Reasoning Models that can Reason in Space](https://arxiv.org/abs/2508.07917)<br><sub>MolmoAct：具备空间推理能力的动作模型</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Reasons about depth and action trajectories for single-arm manipulation.<br><sub>对单臂操作中的深度与动作轨迹进行空间推理。</sub> | [Ai2 project](https://allenai.org/blog/molmoact)<br><sub>[Ai2 项目](https://allenai.org/blog/molmoact)</sub> |
| <a id="qwen-vla"></a>[Qwen-VLA](https://github.com/QwenLM/Qwen-VLA)<br><sub>Qwen-VLA：视觉–语言–动作模型</sub> | official project<br><sub>官方项目</sub> | Provides VLA models and resources for training and deployment.<br><sub>项目提供视觉语言动作模型及相关训练与部署资源。</sub> | [Official repository](https://github.com/QwenLM/Qwen-VLA)<br><sub>[官方仓库](https://github.com/QwenLM/Qwen-VLA)</sub> |

<a id="training-and-execution"></a>

## Training and Execution

*训练与执行*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> |
| --- | --- | --- |
| <a id="knowledge-insulation"></a>[Knowledge Insulating Vision-Language-Action Models: Train Fast, Run Fast, Generalize Better](https://arxiv.org/abs/2505.23705)<br><sub>知识隔离视觉–语言–动作模型：提高训练与推理速度并增强泛化</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Isolates gradients from continuous action experts to the vision-language backbone to study semantic transfer and training dynamics.<br><sub>隔离连续动作专家传回视觉语言骨干的梯度，研究语义知识迁移与训练动态。</sub> |
| <a id="recap"></a>[π₀.₆* · A VLA That Learns From Experience](https://arxiv.org/abs/2511.14759)<br><sub>π₀.₆*：从经验中学习的视觉–语言–动作模型</sub> | 2025 preprint<br><sub>2025 预印本</sub> | RECAP applies advantage conditioning to reinforce learning from demonstrations, execution experience, and expert corrections.<br><sub>RECAP 使用优势条件化，把示范、策略执行经验和专家纠正用于强化学习。</sub> |
| <a id="rtc"></a>[RTC · Real-Time Execution of Action Chunking Flow Policies](https://arxiv.org/abs/2506.07339)<br><sub>RTC：动作分块流策略的实时执行</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Asynchronously infers the next chunk while executing the current one and joins overlapping actions.<br><sub>执行当前动作块期间异步推理下一块，并对可能重叠的动作进行衔接。</sub> |

Further reading. [VLA Handbook real-robot deployment guide](https://github.com/sou350121/VLA-Handbook/blob/main/deployment/README.md) · [Training and deployment tools](../resources.md#training-tools)

*延伸阅读 [VLA Handbook · 真机部署导航](https://github.com/sou350121/VLA-Handbook/blob/main/deployment/README.md) · [本项目的训练与部署工具](../resources.md#training-tools)。*
