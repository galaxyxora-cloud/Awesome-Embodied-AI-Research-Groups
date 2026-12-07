# World–Action Models / 世界–动作模型

[返回目录](../README.md) · [VLA](vla.md) · [研究团队](../groups.md) · [世界模型评测](../resources.md#world-model-evaluation) · [顶会论文](../conference-papers.md) · [预训练权重](../models.md)

[串联 WAM](#cascaded-wam) · [联合 WAM](#joint-wam) · [可组合框架](#multi-mode-wam) · [世界模型支持 VLA](#world-model-for-vla) · [相关综述](#wam-surveys)

| 分类 | 论文阅读时先看什么 | 代表工作 |
| --- | --- | --- |
| 串联 WAM | 预测结果如何作为动作模块或控制器的输入？ | [UniPi](#unipi) · [Dreamitate](#dreamitate) |
| 联合 WAM | 未来与动作如何共享表示或训练目标？推理时是否还生成未来？ | [DreamZero](#dreamzero) · [LingBot-VA](#lingbot-va) · [Fast-WAM](#fast-wam) |
| 世界模型支持 VLA | 世界预测用于提供特征、训练数据、仿真，还是评测？ | [VPP](#vpp) · [DreamDojo](#dreamdojo) |

未来可表示为视频、潜在特征或状态。一项工作也可支持多种预测顺序，分类以论文的训练或推理机制为依据。[OpenMOSS WAM 综述](https://arxiv.org/abs/2605.12090)

<a id="cascaded-wam"></a>

## 串联 WAM / Cascaded WAMs

先生成局部目标或未来视觉轨迹，再通过动作模块或控制器执行。

| 论文或报告 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="unipi"></a>[UniPi · Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | 2023 预印本 | 先按语言生成未来视频，再用逆动力学从帧间变化推断动作。 | [项目](https://universal-policy.github.io/unipi/) |
| <a id="dreamitate"></a>[Dreamitate: Real-World Visuomotor Policy Learning via Video Generation](https://proceedings.mlr.press/v270/liang25b.html) | CoRL · PMLR 2025 | 根据当前场景生成任务执行视频，并从生成的视觉过程提取控制信号。 | [项目](https://dreamitate.cs.columbia.edu/) |

<a id="joint-wam"></a>

## 联合 WAM / Joint WAMs

联合学习预测与动作。训练目标和部署时实际生成的输出可以不同。

| 论文或报告 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="gr1"></a>[GR-1 · Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | 2023 预印本 | 以视频预测预训练，然后为视觉机器人操作学习动作和未来图像。 | [项目](https://gr1-manipulation.github.io/) |
| <a id="dreamzero"></a>[DreamZero · World Action Models Are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | 2026 预印本 | 在预训练视频扩散骨干上联合生成未来图像与动作，研究跨任务和跨本体迁移。 | [项目](https://dreamzero0.github.io/) · [代码](https://github.com/dreamzero0/dreamzero) |
| <a id="lingbot-va"></a>[LingBot-VA · Causal World Modeling for Robot Control](https://arxiv.org/abs/2601.21998) | RSS 2026 · 预印本链接 | 因果视频–动作建模，以交错方式生成视觉与动作序列。 | [代码](https://github.com/Robbyant/lingbot-va) |
| <a id="lingbot-va-2"></a>[LingBot-VA 2.0 · Native Video-Action Pretraining for Generalizable Robot Control](https://arxiv.org/abs/2607.08639) | 2026 预印本 | 将视频与动作纳入原生联合预训练，服务于通用机器人控制。 | [代码](https://github.com/Robbyant/lingbot-va) |
| <a id="cosmos-policy"></a>[Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | 2026 预印本 | 从 Cosmos 视频预测骨干训练机器人策略，在统一表示中建模动作、未来状态和价值。 | [代码](https://github.com/NVlabs/cosmos-policy) |
| <a id="fast-wam"></a>[Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666) | 2026 预印本 | 训练时保留视频预测监督，部署时直接输出动作。 | [项目代码](https://github.com/AMD-AGI/faster-action-models/tree/main/FastWAM) |
| <a id="mawam"></a>[MAWAM: Joint Imagination for Collaborative Robot Manipulation with a Multi-Agent World Action Model](https://arxiv.org/abs/2611.29501) | 2026 预印本 | 在共享未来预测下生成多机器人动作序列，研究协同操作。 | [论文](https://arxiv.org/abs/2611.29501) |

<a id="multi-mode-wam"></a>

## 可组合框架与多模态基础模型

这些项目整合多个预测目标、推理模式或策略组件。可对照各论文的具体配置。

| 论文或报告 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="3d-vla"></a>[3D-VLA: A 3D Vision-Language-Action Generative World Model](https://proceedings.mlr.press/v235/zhen24a.html) | ICML 2024 | 结合三维表示、目标生成与机器人动作预测。 | [代码](https://github.com/UMass-Embodied-AGI/3D-VLA) |
| <a id="genie-envisioner"></a>[Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://arxiv.org/abs/2508.05635) | 2025 预印本 | 利用未来视频支持动作生成与操作场景建模。 | [项目](https://genie-envisioner.github.io/) |
| <a id="motus"></a>[Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | 2025 预印本 · CVPR 2026 | 以理解、视频生成与动作专家共享骨干，支持联合预测、逆动力学等模式。 | [CVF 正文](https://openaccess.thecvf.com/content/CVPR2026/papers/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.pdf) |
| <a id="openwam"></a>[OpenWAM: An Open Framework for Composable World-Action Models](https://openwam.stanford.edu/) | 2026 项目与论文 | 在共享的因果视频骨干上比较联合预测、先视频后动作、先动作后视频等组合。 | [项目与论文](https://openwam.stanford.edu/) |
| <a id="groot-2"></a>[GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation](https://research.nvidia.com/labs/gear/gr00t-2/) | 2026 技术报告 | 面向人形及双臂操作的基础模型项目，报告涵盖世界–动作建模和多指操作实验。 | [技术报告全文](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf) |

<a id="world-model-for-vla"></a>

## 世界模型支持 VLA / World Models for VLA

未来预测可用于学习策略表征、构建交互环境、合成训练数据或评估策略。

| 论文或报告 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="vpp"></a>[Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803) | 2024 预印本 | 从视频预测模型提取视觉特征，并由机器人动作头生成控制。 | [项目](https://video-prediction-policy.github.io/) |
| <a id="dreamdojo"></a>[DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://proceedings.mlr.press/v306/gao26q.html) | ICML 2026 · 世界模型 | 从第一视角人类视频学习潜在动作和可控机器人未来预测，用于策略评估等任务。 | [代码](https://github.com/NVIDIA/DreamDojo) |

<a id="wam-surveys"></a>

## 相关综述与索引

- [World Action Models: The Next Frontier in Embodied AI](https://arxiv.org/abs/2605.12090) · [OpenMOSS 论文索引](https://github.com/OpenMOSS/Awesome-WAM) · [评测榜单](https://openmoss.ai/Awesome-WAM/leaderboard/)
- [World-Action Models for Robot Learning and Control: A Survey](https://arxiv.org/abs/2609.16074) · [RCL Robotics 阅读报告](https://rcl-robotics.github.io/Awesome-World-Action-Models/reports/)
- [本项目的数据、基准与工具](../resources.md)
