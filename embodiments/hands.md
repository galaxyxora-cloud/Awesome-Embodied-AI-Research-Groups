# Dexterous Hands / 灵巧手

[返回目录](../README.md) · [研究团队](../groups.md) · [数据与评测](../resources.md#policy-evaluation) · [无人机](uavs.md) · [机械臂](arms.md) · [顶会论文](../conference-papers.md)

本页围绕多指机器人手组织资料，涵盖抓取、手内重定向、触觉和双手协同。阅读跨手策略时，重点看每只手的关节自由度、动作重定向、触觉输入和真机验证情况。

## 多指抓取、手内操作与硬件

| 论文 | 来源版本 | 任务与平台 | 项目资源 |
| --- | --- | --- | --- |
| [Learning Dexterous In-Hand Manipulation](https://arxiv.org/abs/1808.00177) | 2018 预印本 | 在仿真中训练多指手做物体重定向，并迁移到真实 Shadow Hand。 | |
| <a id="dexgraspnet"></a>[DexGraspNet: A Large-Scale Robotic Dexterous Grasp Dataset for General Objects Based on Simulation](https://arxiv.org/abs/2210.02697) | ICRA 2023 · 2022 预印本链接 | 大规模模拟多指抓取数据，面向通用物体抓取。 | [项目与数据](https://pku-epic.github.io/DexGraspNet/) |
| <a id="dexart"></a>[DexArt: Benchmarking Generalizable Dexterous Manipulation with Articulated Objects](https://arxiv.org/abs/2305.05706) | CVPR 2023 · 预印本链接 | 带可动部件物体的仿真多指操作任务，评估跨实例泛化。 | [代码](https://github.com/Kami-code/dexart-release) |
| <a id="leap"></a>[LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning](https://v1.leaphand.com/) | RSS 2023 · 项目页 | 多指手平台、仿真模型与遥操作，支持真实手部操作实验。 | [硬件与代码](https://v1.leaphand.com/) |
| <a id="rotating-without-seeing"></a>[Rotating without Seeing: Towards In-hand Dexterity through Touch](https://arxiv.org/abs/2303.10880) | RSS 2023 · 预印本链接 | 通过触觉和本体感知完成手内旋转。 | [项目](https://touchdexterity.github.io/) |

## 遥操作、人手示范与跨手 VLA

| 论文 | 来源版本 | 任务与平台 | 项目资源 |
| --- | --- | --- | --- |
| <a id="anyteleop"></a>[AnyTeleop: A General Vision-Based Dexterous Robot Arm-Hand Teleoperation System](https://arxiv.org/abs/2307.04577) | RSS 2023 · 预印本链接 | 通过视觉估计与手部重定向遥操作不同机械臂和机器人手组合。 | [动作重定向组件](https://github.com/dexsuite/dex-retargeting) |
| <a id="dexumi"></a>[DexUMI: Using Human Hand as the Universal Manipulation Interface for Dexterous Manipulation](https://arxiv.org/abs/2505.21864) | 2025 预印本 | 将人手示范迁移到不同的多指手，配合可穿戴采集和视觉对齐。 | [项目](https://dex-umi.github.io/) · [数据](https://huggingface.co/datasets/real-stanford/DexUMI) |
| <a id="cross-hand-vla"></a>[Cross-Hand Latent Representation for Vision-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2026/papers/Jiang_Cross-Hand_Latent_Representation_for_Vision-Language-Action_Models_CVPR_2026_paper.pdf) | CVPR 2026 | 学习跨多指手的潜在动作表征，并用于 VLA 策略。 | |
| <a id="unidex"></a>[UniDex: A Robot Foundation Suite for Universal Dexterous Hand Control from Egocentric Human Videos](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_UniDex_A_Robot_Foundation_Suite_for_Universal_Dexterous_Hand_Control_CVPR_2026_paper.pdf) | CVPR 2026 | 利用第一视角人手视频建立通用灵巧手控制的训练与评测资源。 | |
| <a id="dexora"></a>[Dexora: Open-Source VLA for High-DoF Bimanual Dexterity](https://github.com/dexoravla/Dexora) | ICRA 2026 · 官方项目 | 面向双臂双手的高自由度语言条件操作。 | [代码](https://github.com/dexoravla/Dexora) |

跨本体基础模型中，可结合 [GR00T N1](../papers/vla.md#groot) 和 [GR00T 2](../papers/wam.md#groot-2) 查阅人形与多指实验。
