# World–Action Models

*世界–动作模型*

[Back to README](../README.md) · [VLA](vla.md) · [Research groups](../groups.md) · [World model evaluation](../resources.md#world-model-evaluation) · [Conference papers](../conference-papers.md) · [Pretrained checkpoints](../models.md)

*[返回目录](../README.md) · [VLA](vla.md) · [研究团队](../groups.md) · [世界模型评测](../resources.md#world-model-evaluation) · [顶会论文](../conference-papers.md) · [预训练权重](../models.md)*

[Cascaded WAMs](#cascaded-wam) · [Joint WAMs](#joint-wam) · [Composable frameworks](#multi-mode-wam) · [World models for VLA](#world-model-for-vla) · [Surveys](#wam-surveys)

*[串联 WAM](#cascaded-wam) · [联合 WAM](#joint-wam) · [可组合框架](#multi-mode-wam) · [世界模型支持 VLA](#world-model-for-vla) · [相关综述](#wam-surveys)*

| Category<br><sub>分类</sub> | What to look for<br><sub>论文阅读时先看什么</sub> | Representative work<br><sub>代表工作</sub> |
| --- | --- | --- |
| Cascaded WAMs<br><sub>串联 WAM</sub> | How does the predicted future become input to an action module or controller?<br><sub>预测结果如何作为动作模块或控制器的输入？</sub> | [UniPi](#unipi) · [Dreamitate](#dreamitate) |
| Joint WAMs<br><sub>联合 WAM</sub> | How do predictions and actions share representations or objectives? Does inference generate a future?<br><sub>未来与动作如何共享表示或训练目标？推理时是否还生成未来？</sub> | [DreamZero](#dreamzero) · [LingBot-VA](#lingbot-va) · [Fast-WAM](#fast-wam) |
| World models for VLA<br><sub>世界模型支持 VLA</sub> | Does prediction provide features, training data, a simulator, or an evaluation environment?<br><sub>世界预测用于提供特征、训练数据、仿真，还是评测？</sub> | [VPP](#vpp) · [DreamDojo](#dreamdojo) |

A predicted future can be a video, latent feature, or state. Models may support several prediction orders, and the categories reflect their training or inference mechanisms. [OpenMOSS WAM survey](https://arxiv.org/abs/2605.12090)

*未来可表示为视频、潜在特征或状态。一项工作也可支持多种预测顺序，分类以论文的训练或推理机制为依据。[OpenMOSS WAM 综述](https://arxiv.org/abs/2605.12090)*

<a id="cascaded-wam"></a>

## Cascaded WAMs

*串联 WAM*

Generate a local goal or future visual trajectory before executing it through an action module or controller.

*先生成局部目标或未来视觉轨迹，再通过动作模块或控制器执行。*

| Paper or report<br><sub>论文或报告</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> | Project resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="unipi"></a>[UniPi · Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111)<br><sub>UniPi：通过文本引导的视频生成学习通用策略</sub> | 2023 preprint<br><sub>2023 预印本</sub> | First generates a language-conditioned future video, then recovers actions between frames with inverse dynamics.<br><sub>先按语言生成未来视频，再用逆动力学从帧间变化推断动作。</sub> | [Project](https://universal-policy.github.io/unipi/)<br><sub>[项目](https://universal-policy.github.io/unipi/)</sub> |
| <a id="dreamitate"></a>[Dreamitate: Real-World Visuomotor Policy Learning via Video Generation](https://proceedings.mlr.press/v270/liang25b.html)<br><sub>Dreamitate：通过视频生成学习真实世界视觉运动策略</sub> | CoRL · PMLR 2025 | Generates a video of task execution from the current scene and extracts control signals from it.<br><sub>根据当前场景生成任务执行视频，并从生成的视觉过程提取控制信号。</sub> | [Project](https://dreamitate.cs.columbia.edu/)<br><sub>[项目](https://dreamitate.cs.columbia.edu/)</sub> |

<a id="joint-wam"></a>

## Joint WAMs

*联合 WAM*

Learn predictions and actions jointly. Training objectives and deployment outputs can differ.

*联合学习预测与动作。训练目标和部署时实际生成的输出可以不同。*

| Paper or report<br><sub>论文或报告</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> | Project resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="gr1"></a>[GR-1 · Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139)<br><sub>GR-1：释放大规模视频生成预训练在视觉机器人操作中的潜力</sub> | 2023 preprint<br><sub>2023 预印本</sub> | Pretrains on video prediction, then learns actions and future images for visuomotor manipulation.<br><sub>以视频预测预训练，然后为视觉机器人操作学习动作和未来图像。</sub> | [Project](https://gr1-manipulation.github.io/)<br><sub>[项目](https://gr1-manipulation.github.io/)</sub> |
| <a id="dreamzero"></a>[DreamZero · World Action Models Are Zero-shot Policies](https://arxiv.org/abs/2602.15922)<br><sub>DreamZero：世界动作模型是零样本策略</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Jointly generates future images and actions using a pretrained video diffusion backbone, with cross-task and cross-embodiment experiments.<br><sub>在预训练视频扩散骨干上联合生成未来图像与动作，研究跨任务和跨本体迁移。</sub> | [Project](https://dreamzero0.github.io/) · [Code](https://github.com/dreamzero0/dreamzero)<br><sub>[项目](https://dreamzero0.github.io/) · [代码](https://github.com/dreamzero0/dreamzero)</sub> |
| <a id="lingbot-va"></a>[LingBot-VA · Causal World Modeling for Robot Control](https://arxiv.org/abs/2601.21998)<br><sub>LingBot-VA：面向机器人控制的因果世界建模</sub> | RSS 2026 · preprint link<br><sub>RSS 2026 · 预印本链接</sub> | Uses causal video–action modeling to interleave visual and action generation.<br><sub>因果视频–动作建模，以交错方式生成视觉与动作序列。</sub> | [Code](https://github.com/Robbyant/lingbot-va)<br><sub>[代码](https://github.com/Robbyant/lingbot-va)</sub> |
| <a id="lingbot-va-2"></a>[LingBot-VA 2.0 · Native Video-Action Pretraining for Generalizable Robot Control](https://arxiv.org/abs/2607.08639)<br><sub>LingBot-VA 2.0：面向可泛化控制的原生视频动作预训练</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Jointly pretrains on video and actions for generalist robot control.<br><sub>将视频与动作纳入原生联合预训练，服务于通用机器人控制。</sub> | [Code](https://github.com/Robbyant/lingbot-va)<br><sub>[代码](https://github.com/Robbyant/lingbot-va)</sub> |
| <a id="cosmos-policy"></a>[Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163)<br><sub>Cosmos Policy：微调视频模型以支持视觉运动控制与规划</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Trains a policy from the Cosmos video backbone to model actions, future states, and value jointly.<br><sub>从 Cosmos 视频预测骨干训练机器人策略，在统一表示中建模动作、未来状态和价值。</sub> | [Code](https://github.com/NVlabs/cosmos-policy)<br><sub>[代码](https://github.com/NVlabs/cosmos-policy)</sub> |
| <a id="fast-wam"></a>[Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666)<br><sub>Fast-WAM：世界动作模型在测试时需要想象未来吗？</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Retains video-prediction supervision in training and directly outputs actions at deployment.<br><sub>训练时保留视频预测监督，部署时直接输出动作。</sub> | [Project code](https://github.com/AMD-AGI/faster-action-models/tree/main/FastWAM)<br><sub>[项目代码](https://github.com/AMD-AGI/faster-action-models/tree/main/FastWAM)</sub> |
| <a id="mawam"></a>[MAWAM: Joint Imagination for Collaborative Robot Manipulation with a Multi-Agent World Action Model](https://arxiv.org/abs/2611.29501)<br><sub>MAWAM：用多智能体世界动作模型协作想象机器人操作</sub> | 2026 preprint<br><sub>2026 预印本</sub> | Generates actions for multiple robots conditioned on a shared predicted future.<br><sub>在共享未来预测下生成多机器人动作序列，研究协同操作。</sub> | [Paper](https://arxiv.org/abs/2611.29501)<br><sub>[论文](https://arxiv.org/abs/2611.29501)</sub> |

<a id="multi-mode-wam"></a>

## Composable Frameworks and Multimodal Foundation Models

*可组合框架与多模态基础模型*

These projects combine prediction objectives, inference modes, or policy components. Check the configurations in the original papers.

*这些项目整合多个预测目标、推理模式或策略组件。可对照各论文的具体配置。*

| Paper or report<br><sub>论文或报告</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> | Project resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="3d-vla"></a>[3D-VLA: A 3D Vision-Language-Action Generative World Model](https://proceedings.mlr.press/v235/zhen24a.html)<br><sub>3D-VLA：三维视觉–语言–动作生成式世界模型</sub> | ICML 2024 | Combines 3D representations, goal generation, and robot-action prediction.<br><sub>结合三维表示、目标生成与机器人动作预测。</sub> | [Code](https://github.com/UMass-Embodied-AGI/3D-VLA)<br><sub>[代码](https://github.com/UMass-Embodied-AGI/3D-VLA)</sub> |
| <a id="genie-envisioner"></a>[Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://arxiv.org/abs/2508.05635)<br><sub>Genie Envisioner：面向机器人操作的统一世界基础平台</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Uses future video to support action generation and manipulation-scene modeling.<br><sub>利用未来视频支持动作生成与操作场景建模。</sub> | [Project](https://genie-envisioner.github.io/)<br><sub>[项目](https://genie-envisioner.github.io/)</sub> |
| <a id="motus"></a>[Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030)<br><sub>Motus：统一潜在动作世界模型</sub> | 2025 preprint · CVPR 2026<br><sub>2025 预印本 · CVPR 2026</sub> | Shares a backbone across understanding, video, and action experts, with joint prediction and inverse-dynamics modes.<br><sub>以理解、视频生成与动作专家共享骨干，支持联合预测、逆动力学等模式。</sub> | [Full paper on CVF](https://openaccess.thecvf.com/content/CVPR2026/papers/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.pdf)<br><sub>[CVF 正文](https://openaccess.thecvf.com/content/CVPR2026/papers/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.pdf)</sub> |
| <a id="openwam"></a>[OpenWAM: An Open Framework for Composable World-Action Models](https://openwam.stanford.edu/)<br><sub>OpenWAM：面向可组合世界动作模型的开放框架</sub> | 2026 project and paper<br><sub>2026 项目与论文</sub> | Compares joint, video-then-action, and action-then-video modeling on a shared causal video backbone.<br><sub>在共享的因果视频骨干上比较联合预测、先视频后动作、先动作后视频等组合。</sub> | [Project and paper](https://openwam.stanford.edu/)<br><sub>[项目与论文](https://openwam.stanford.edu/)</sub> |
| <a id="groot-2"></a>[GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation](https://research.nvidia.com/labs/gear/gr00t-2/)<br><sub>GR00T 2：面向泛化、灵巧性与适配的机器人基础模型扩展</sub> | 2026 technical report<br><sub>2026 技术报告</sub> | A humanoid and bimanual foundation-model project with world–action modeling and multi-finger experiments.<br><sub>面向人形及双臂操作的基础模型项目，报告涵盖世界–动作建模和多指操作实验。</sub> | [Full technical report](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf)<br><sub>[技术报告全文](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf)</sub> |

<a id="world-model-for-vla"></a>

## World Models for VLA

*世界模型支持 VLA*

Future prediction can support policy representations, interactive environments, synthetic training data, or policy evaluation.

*未来预测可用于学习策略表征、构建交互环境、合成训练数据或评估策略。*

| Paper or report<br><sub>论文或报告</sub> | Version<br><sub>来源版本</sub> | Focus<br><sub>研究内容</sub> | Project resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="vpp"></a>[Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803)<br><sub>视频预测策略：基于预测视觉表征的通用机器人策略</sub> | 2024 preprint<br><sub>2024 预印本</sub> | Extracts visual features from a video-prediction model and uses a robot action head for control.<br><sub>从视频预测模型提取视觉特征，并由机器人动作头生成控制。</sub> | [Project](https://video-prediction-policy.github.io/)<br><sub>[项目](https://video-prediction-policy.github.io/)</sub> |
| <a id="dreamdojo"></a>[DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://proceedings.mlr.press/v306/gao26q.html)<br><sub>DreamDojo：从大规模人类视频学习的通用机器人世界模型</sub> | ICML 2026 · world model<br><sub>ICML 2026 · 世界模型</sub> | Uses egocentric human video to learn latent actions and controllable future predictions, including for policy evaluation.<br><sub>从第一视角人类视频学习潜在动作和可控机器人未来预测，用于策略评估等任务。</sub> | [Code](https://github.com/NVIDIA/DreamDojo)<br><sub>[代码](https://github.com/NVIDIA/DreamDojo)</sub> |

<a id="wam-surveys"></a>

## Surveys and Indexes

*相关综述与索引*

- [World Action Models: The Next Frontier in Embodied AI](https://arxiv.org/abs/2605.12090) · [OpenMOSS paper index](https://github.com/OpenMOSS/Awesome-WAM) · [Evaluation leaderboard](https://openmoss.ai/Awesome-WAM/leaderboard/)<br><sub>[World Action Models: The Next Frontier in Embodied AI](https://arxiv.org/abs/2605.12090) · [OpenMOSS 论文索引](https://github.com/OpenMOSS/Awesome-WAM) · [评测榜单](https://openmoss.ai/Awesome-WAM/leaderboard/)</sub>
- [World-Action Models for Robot Learning and Control: A Survey](https://arxiv.org/abs/2609.16074) · [RCL Robotics reading notes](https://rcl-robotics.github.io/Awesome-World-Action-Models/reports/)<br><sub>[World-Action Models for Robot Learning and Control: A Survey](https://arxiv.org/abs/2609.16074) · [RCL Robotics 阅读报告](https://rcl-robotics.github.io/Awesome-World-Action-Models/reports/)</sub>
- [Data, benchmarks, and tools](../resources.md)<br><sub>[本项目的数据、基准与工具](../resources.md)</sub>
