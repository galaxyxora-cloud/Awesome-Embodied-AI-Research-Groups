# World–Action Models / 世界–动作模型

[返回目录](../README.md) · [VLA](vla.md) · [研究团队](../groups.md)

本页按预测未来和产生动作的关系组织论文。「未来」可以是像素视频、潜在视觉表征或机器人状态。较早的工作也按机制归入相应方向，标签用于检索。

## 从视觉未来到动作

| 论文 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="unipi"></a>[UniPi · Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | 2023 预印本 | 先按语言生成未来视频，再用逆动力学从帧间变化推断动作。 | [项目](https://universal-policy.github.io/unipi/) |
| <a id="gr1"></a>[GR-1 · Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | 2023 预印本 | 以视频预测预训练，然后为视觉机器人操作学习动作和未来图像。 | [项目](https://gr1-manipulation.github.io/) |
| <a id="3d-vla"></a>[3D-VLA: A 3D Vision-Language-Action Generative World Model](https://proceedings.mlr.press/v235/zhen24a.html) | ICML 2024 | 结合三维表示、目标生成与机器人动作预测。 | [代码](https://github.com/UMass-Embodied-AGI/3D-VLA) |

## 世界预测与动作生成

| 论文或报告 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="genie-envisioner"></a>[Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://arxiv.org/abs/2508.05635) | 2025 预印本 | 利用未来视频支持动作生成与操作场景建模。 | [项目](https://genie-envisioner.github.io/) |
| <a id="motus"></a>[Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | 2025 预印本 · CVPR 2026 | 以理解、视频生成与动作专家共享骨干，支持联合预测、逆动力学等模式。 | [CVF 正文](https://openaccess.thecvf.com/content/CVPR2026/papers/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.pdf) |
| <a id="dreamzero"></a>[DreamZero · World Action Models Are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | 2026 预印本 | 在预训练视频扩散骨干上联合生成未来图像与动作，研究跨任务和跨本体迁移。 | [项目](https://dreamzero0.github.io/) · [代码](https://github.com/dreamzero0/dreamzero) |
| <a id="lingbot-va"></a>[LingBot-VA · Causal World Modeling for Robot Control](https://arxiv.org/abs/2601.21998) | RSS 2026 · 预印本链接 | 因果视频–动作建模，以交错方式生成视觉与动作序列。 | [代码](https://github.com/Robbyant/lingbot-va) |
| [LingBot-VA 2.0 · Native Video-Action Pretraining for Generalizable Robot Control](https://arxiv.org/abs/2607.08639) | 2026 预印本 | 将视频与动作纳入原生联合预训练，服务于通用机器人控制。 | [代码](https://github.com/Robbyant/lingbot-va) |
| <a id="cosmos-policy"></a>[Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | 2026 预印本 | 从 Cosmos 视频预测骨干训练机器人策略，在统一表示中建模动作、未来状态和价值。 | [代码](https://github.com/NVlabs/cosmos-policy) |
| <a id="openwam"></a>[OpenWAM: An Open Framework for Composable World-Action Models](https://openwam.stanford.edu/) | 2026 项目与论文 | 在共享的因果视频骨干上比较联合预测、先视频后动作、先动作后视频等组合。 | [项目与论文](https://openwam.stanford.edu/) |
| <a id="groot-2"></a>[GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation](https://research.nvidia.com/labs/gear/gr00t-2/) | 2026 技术报告 | 面向人形及双臂操作的基础模型项目，报告涵盖世界–动作建模和多指操作实验。 | [技术报告全文](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf) |
| <a id="mawam"></a>[MAWAM: Joint Imagination for Collaborative Robot Manipulation with a Multi-Agent World Action Model](https://arxiv.org/abs/2611.29501) | 2026 预印本 | 在共享未来预测下生成多机器人动作序列，研究协同操作。 | [论文](https://arxiv.org/abs/2611.29501) |

## 相邻方向 / 预测与仿真

| 论文 | 来源版本 | 研究内容 | 项目资源 |
| --- | --- | --- | --- |
| <a id="dreamdojo"></a>[DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://proceedings.mlr.press/v306/gao26q.html) | ICML 2026 · 世界模型 | 从第一视角人类视频学习潜在动作和可控机器人未来预测，用于策略评估等任务。 | [代码](https://github.com/NVIDIA/DreamDojo) |

进一步阅读 [World-Action Models for Robot Learning and Control: A Survey](https://arxiv.org/abs/2609.16074)。
