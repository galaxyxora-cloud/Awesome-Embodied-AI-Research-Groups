# Awesome Embodied AI Research Groups

具身智能研究团队、代表论文与开放资源索引，聚焦 **Vision–Language–Action（VLA）**、**World–Action Models（WAM）**，以及无人机、机械臂和灵巧手上的研究。

A curated directory of embodied AI research groups, papers, and resources for VLA, WAM, and robot learning across aerial robots, robot arms, and dexterous hands.

## Contents / 目录

- [Related Collections / 相关整理](#related-collections)
- [Research Groups / 研究团队](groups.md)
- [Papers by Method / 按研究方向读论文](#papers-by-method)
- [Papers by Embodiment / 按研究对象读论文](#papers-by-embodiment)
- [How to Contribute / 贡献方式](#contributing)

<a id="related-collections"></a>

## Related Collections / 相关整理

| 方向 | 资源 | 内容 |
| --- | --- | --- |
| VLA | [Awesome VLA · junzheyi](https://github.com/junzheyi/awesome-vla) | 模型、开放权重与基准 |
| WAM | [Awesome World-Action Models · RCL Robotics](https://rcl-robotics.github.io/Awesome-World-Action-Models/) | 综述、论文索引与阅读报告 |
| WAM | [World Action Models: A Survey](https://world-action-models.github.io/) | 按世界建模与动作生成方式组织的方法谱系 |
| 无人机 | [Awesome VLA for UAVs](https://github.com/TheBrainLab/Awesome-VLA-UAVs) | 无人机 VLA、VLN 论文与数据 |
| 无人机 | [Awesome UAV VLN](https://github.com/earth-insights/awesome-uav-vln) | 空中导航、指令跟随与交互 |
| 机械臂 | [Awesome Learning for Manipulation](https://github.com/Noietch/Awesome-Learning-for-Manipulation) | 操作策略、数据集与评测 |
| 灵巧手 | [Awesome Dexterous Manipulation](https://github.com/chang-xinhai/Awesome-Dexterous-Manipulation) | 灵巧操作论文与开源项目 |
| 灵巧手 | [Dexhands Association](https://dexhands.org/) | 多指手硬件、数据集和项目目录 |
| 数据 | [Awesome VLA Data Collection, Synthesis & Curation](https://github.com/AIDASLab/Awesome-VLA-Data-Collection-Synthesis-Curation) | 真机采集、数据合成与评测 |
| 工具 | [LeRobot](https://github.com/huggingface/lerobot) | 机器人数据、训练与评测工具 |

<a id="papers-by-method"></a>

## Papers by Method / 按研究方向读论文

| 方向 | 关注的问题 | 论文入口 |
| --- | --- | --- |
| [VLA](papers/vla.md) | 如何从视觉观察与语言指令生成机器人动作 | [RT-2](papers/vla.md#rt-2) · [OpenVLA](papers/vla.md#openvla) · [π₀ 系列](papers/vla.md#pi-series) |
| [WAM 与机器人世界模型](papers/wam.md) | 如何把动作生成和预测未来观察、状态或视觉表征结合起来 | [UniPi](papers/wam.md#unipi) · [DreamZero](papers/wam.md#dreamzero) · [Motus](papers/wam.md#motus) · [OpenWAM](papers/wam.md#openwam) |

一项工作可以同时具有 VLA 和 WAM 特征。WAM 页也收录用于预测或仿真的相邻工作，并以「世界模型」单独标注。年份采用所链接论文版本的年份。表中的「预印本」和「技术报告」指当前所链接的来源版本，项目发布另行标注。

<a id="papers-by-embodiment"></a>

## Papers by Embodiment / 按研究对象读论文

| 研究对象 | 任务与分类 | 代表工作 |
| --- | --- | --- |
| [无人机 / UAVs](embodiments/uavs.md) | 空中语言导航、连续飞行控制、空中操作 | [AerialVLN](embodiments/uavs.md#aerialvln) · [TravelUAV](embodiments/uavs.md#traveluav) · [AIR-VLA](embodiments/uavs.md#air-vla) |
| [机械臂 / Robot Arms](embodiments/arms.md) | 单臂、双臂、跨本体策略、数据与评测 | [ACT / ALOHA](embodiments/arms.md#act) · [Diffusion Policy](embodiments/arms.md#diffusion-policy) · [DROID](embodiments/arms.md#droid) |
| [灵巧手 / Dexterous Hands](embodiments/hands.md) | 多指抓取、手内操作、触觉、遥操作、人手数据迁移 | [DexGraspNet](embodiments/hands.md#dexgraspnet) · [DexUMI](embodiments/hands.md#dexumi) · [Cross-Hand VLA](embodiments/hands.md#cross-hand-vla) |

<a id="contributing"></a>

## How to Contribute / 贡献方式

欢迎提交 Issue 或 PR。新增论文时请提供**正式标题、年份与来源版本、官方论文链接、实验对象**，用一句话说明其研究内容。新增团队时请提供**官方主页或项目页**，并链接可核对归属的代表工作。多机构合作可在代表论文和团队表交叉引用，同一工作沿用已有条目。

初版整理于 2026-12-07。目录组织参考 [Awesome Low-Level Vision Research Groups](https://github.com/Kobaayyy/Awesome-Low-Level-Vision-Research-Groups)。
