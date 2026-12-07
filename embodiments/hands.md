# Dexterous Hands

*灵巧手*

[Back to README](../README.md) · [Research groups](../groups.md) · [Data and evaluation](../resources.md#policy-evaluation) · [UAVs](uavs.md) · [Robot arms](arms.md) · [Conference papers](../conference-papers.md)

*[返回目录](../README.md) · [研究团队](../groups.md) · [数据与评测](../resources.md#policy-evaluation) · [无人机](uavs.md) · [机械臂](arms.md) · [顶会论文](../conference-papers.md)*

This page covers grasping, in-hand reorientation, touch, and two-hand coordination for multi-finger robot hands. For cross-hand policies, check joint degrees of freedom, action retargeting, tactile inputs, and hardware validation.

*本页围绕多指机器人手组织资料，涵盖抓取、手内重定向、触觉和双手协同。阅读跨手策略时，重点看每只手的关节自由度、动作重定向、触觉输入和真机验证情况。*

## Multi-Finger Grasping, In-Hand Manipulation, and Hardware

*多指抓取、手内操作与硬件*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Task and platform<br><sub>任务与平台</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| [Learning Dexterous In-Hand Manipulation](https://arxiv.org/abs/1808.00177)<br><sub>学习灵巧手内操作</sub> | 2018 preprint<br><sub>2018 预印本</sub> | Trains a multi-finger hand in simulation to reorient objects and transfers to a physical Shadow Hand.<br><sub>在仿真中训练多指手做物体重定向，并迁移到真实 Shadow Hand。</sub> |  |
| <a id="dexgraspnet"></a>[DexGraspNet: A Large-Scale Robotic Dexterous Grasp Dataset for General Objects Based on Simulation](https://arxiv.org/abs/2210.02697)<br><sub>DexGraspNet：通用物体的大规模仿真灵巧抓取数据集</sub> | ICRA 2023 · 2022 preprint link<br><sub>ICRA 2023 · 2022 预印本链接</sub> | Large simulated multi-finger grasp dataset for general objects.<br><sub>大规模模拟多指抓取数据，面向通用物体抓取。</sub> | [Project and data](https://pku-epic.github.io/DexGraspNet/)<br><sub>[项目与数据](https://pku-epic.github.io/DexGraspNet/)</sub> |
| <a id="dexart"></a>[DexArt: Benchmarking Generalizable Dexterous Manipulation with Articulated Objects](https://arxiv.org/abs/2305.05706)<br><sub>DexArt：关节物体的可泛化灵巧操作基准</sub> | CVPR 2023 · preprint link<br><sub>CVPR 2023 · 预印本链接</sub> | Simulated multi-finger tasks on articulated objects to evaluate generalization across instances.<br><sub>带可动部件物体的仿真多指操作任务，评估跨实例泛化。</sub> | [Code](https://github.com/Kami-code/dexart-release)<br><sub>[代码](https://github.com/Kami-code/dexart-release)</sub> |
| <a id="leap"></a>[LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning](https://v1.leaphand.com/)<br><sub>LEAP Hand：低成本、高效、仿生的机器人学习用手</sub> | RSS 2023 · project page<br><sub>RSS 2023 · 项目页</sub> | A multi-finger platform with simulation and teleoperation for real manipulation experiments.<br><sub>多指手平台、仿真模型与遥操作，支持真实手部操作实验。</sub> | [Hardware and code](https://v1.leaphand.com/)<br><sub>[硬件与代码](https://v1.leaphand.com/)</sub> |
| <a id="rotating-without-seeing"></a>[Rotating without Seeing: Towards In-hand Dexterity through Touch](https://arxiv.org/abs/2303.10880)<br><sub>无需观看的旋转：用触觉实现手内灵巧操作</sub> | RSS 2023 · preprint link<br><sub>RSS 2023 · 预印本链接</sub> | Uses tactile and proprioceptive input to rotate objects in hand.<br><sub>通过触觉和本体感知完成手内旋转。</sub> | [Project](https://touchdexterity.github.io/)<br><sub>[项目](https://touchdexterity.github.io/)</sub> |

## Teleoperation, Human-Hand Demonstrations, and Cross-Hand VLA

*遥操作、人手示范与跨手 VLA*

| Paper<br><sub>论文</sub> | Version<br><sub>来源版本</sub> | Task and platform<br><sub>任务与平台</sub> | Resources<br><sub>项目资源</sub> |
| --- | --- | --- | --- |
| <a id="anyteleop"></a>[AnyTeleop: A General Vision-Based Dexterous Robot Arm-Hand Teleoperation System](https://arxiv.org/abs/2307.04577)<br><sub>AnyTeleop：适用于机械臂与灵巧手的通用视觉遥操作系统</sub> | RSS 2023 · preprint link<br><sub>RSS 2023 · 预印本链接</sub> | Uses vision and hand retargeting to teleoperate different arm–hand combinations.<br><sub>通过视觉估计与手部重定向遥操作不同机械臂和机器人手组合。</sub> | [Motion retargeting component](https://github.com/dexsuite/dex-retargeting)<br><sub>[动作重定向组件](https://github.com/dexsuite/dex-retargeting)</sub> |
| <a id="dexumi"></a>[DexUMI: Using Human Hand as the Universal Manipulation Interface for Dexterous Manipulation](https://arxiv.org/abs/2505.21864)<br><sub>DexUMI：以人手作为通用灵巧操作接口</sub> | 2025 preprint<br><sub>2025 预印本</sub> | Transfers human-hand demonstrations to different multi-finger hands with wearable capture and visual alignment.<br><sub>将人手示范迁移到不同的多指手，配合可穿戴采集和视觉对齐。</sub> | [Project](https://dex-umi.github.io/) · [Data](https://huggingface.co/datasets/real-stanford/DexUMI)<br><sub>[项目](https://dex-umi.github.io/) · [数据](https://huggingface.co/datasets/real-stanford/DexUMI)</sub> |
| <a id="cross-hand-vla"></a>[Cross-Hand Latent Representation for Vision-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2026/papers/Jiang_Cross-Hand_Latent_Representation_for_Vision-Language-Action_Models_CVPR_2026_paper.pdf)<br><sub>视觉–语言–动作模型的跨手潜在表征</sub> | CVPR 2026 | Learns latent actions that transfer across multi-finger hands and integrates them into VLA policies.<br><sub>学习跨多指手的潜在动作表征，并用于 VLA 策略。</sub> |  |
| <a id="unidex"></a>[UniDex: A Robot Foundation Suite for Universal Dexterous Hand Control from Egocentric Human Videos](https://openaccess.thecvf.com/content/CVPR2026/papers/Zhang_UniDex_A_Robot_Foundation_Suite_for_Universal_Dexterous_Hand_Control_CVPR_2026_paper.pdf)<br><sub>UniDex：从第一视角人手视频构建通用灵巧手控制套件</sub> | CVPR 2026 | Uses egocentric human-hand video to build training and evaluation resources for general hand control.<br><sub>利用第一视角人手视频建立通用灵巧手控制的训练与评测资源。</sub> |  |
| <a id="dexora"></a>[Dexora: Open-Source VLA for High-DoF Bimanual Dexterity](https://github.com/dexoravla/Dexora)<br><sub>Dexora：面向高自由度双手灵巧操作的开源 VLA</sub> | ICRA 2026 · official project<br><sub>ICRA 2026 · 官方项目</sub> | Language-conditioned, high-DoF manipulation with two arms and two hands.<br><sub>面向双臂双手的高自由度语言条件操作。</sub> | [Code](https://github.com/dexoravla/Dexora)<br><sub>[代码](https://github.com/dexoravla/Dexora)</sub> |

For humanoid and multi-finger experiments in broader foundation models, see [GR00T N1](../papers/vla.md#groot) · [GR00T 2](../papers/wam.md#groot-2)

*跨本体基础模型中，可结合 [GR00T N1](../papers/vla.md#groot) 和 [GR00T 2](../papers/wam.md#groot-2) 查阅人形与多指实验。*
