# Awesome Embodied AI Research Groups

具身智能研究团队、代表论文与开放资源索引，聚焦 **Vision–Language–Action（VLA）**、**World–Action Models（WAM）**，以及无人机、机械臂和灵巧手上的研究。

A curated directory of embodied AI research groups, papers, and resources for VLA, WAM, and robot learning across aerial robots, robot arms, and dexterous hands.

**[在线浏览论文索引](https://galaxyxora-cloud.github.io/Awesome-Embodied-AI-Research-Groups/)** · [自动收录与待核验候选](auto-papers.md)

## Contents / 目录

- [Start Here / 快速入门](#start-here)
- [Related Collections / 相关整理](#related-collections)
- [Research Groups / 研究团队](groups.md)
- [Conference Papers 2024–2026 / 三年顶会论文](conference-papers.md)
- [Automatic Paper Feed / 上游论文自动收录](auto-papers.md)
- [Papers by Method / 按研究方向读论文](#papers-by-method)
- [Papers by Embodiment / 按研究对象读论文](#papers-by-embodiment)
- [Data, Benchmarks & Tools / 数据、基准与工具](resources.md)
- [Pretrained Models & Baselines / 预训练权重与基线](models.md)
- [Upstream Updates / 上游更新](upstream-updates.md)
- [Acknowledgments / 致谢](#acknowledgments)
- [How to Contribute / 贡献方式](#contributing)

<a id="start-here"></a>

## Start Here / 快速入门

| 我想了解 | 从这里读起 |
| --- | --- |
| VLA 怎么生成动作 | [动作表示与生成](papers/vla.md#action-design) → [RT-2](papers/vla.md#rt-2) · [OpenVLA](papers/vla.md#openvla) · [π₀](papers/vla.md#pi0) |
| VLA 怎么训练和执行 | [微调、强化学习与实时执行](papers/vla.md#training-and-execution) → [数据、基准与工具](resources.md) |
| WAM 怎么结合预测和控制 | [串联预测](papers/wam.md#cascaded-wam) → [联合建模](papers/wam.md#joint-wam) → [世界模型如何支持 VLA](papers/wam.md#world-model-for-vla) |
| 哪些团队在做我的研究对象 | [研究团队](groups.md) · [无人机](embodiments/uavs.md) · [机械臂](embodiments/arms.md) · [灵巧手](embodiments/hands.md) |
| 筛选与搜索论文 | [在线论文索引](https://galaxyxora-cloud.github.io/Awesome-Embodied-AI-Research-Groups/) · [自动收录](auto-papers.md#verified-papers) · [待核验候选](auto-papers.md#review-leads) |
| 近三年各方向有哪些顶会论文 | [2026](conference-papers.md#year-2026) · [2025](conference-papers.md#year-2025) · [2024](conference-papers.md#year-2024) · [PaperNotes 分类](conference-papers.md#papernotes-categories) |
| 怎么选实验资源 | [预训练权重与复现基线](models.md) · [数据下载](resources.md#training-data) · [机器人策略评测](resources.md#policy-evaluation) · [世界模型评测](resources.md#world-model-evaluation) |

<a id="related-collections"></a>

## Related Collections / 相关整理

| 方向 | 资源 | 内容 |
| --- | --- | --- |
| 顶会导读 | [AI Paper Notes](https://papernotes.org/) | 按会议与主题浏览中文导读。近期具身智能的分类入口见[顶会论文索引](conference-papers.md#papernotes-categories)。 |
| VLA | [VLA Handbook · sou350121](https://github.com/sou350121/VLA-Handbook/tree/main) | 中文理论、论文与部署路线 · [论文索引](https://github.com/sou350121/VLA-Handbook/blob/main/theory/foundation/paper_index.md) · [部署导航](https://github.com/sou350121/VLA-Handbook/blob/main/deployment/README.md) |
| WAM | [Awesome-WAM · OpenMOSS](https://github.com/OpenMOSS/Awesome-WAM) | 论文分类与阅读笔记 · [综述](https://arxiv.org/abs/2605.12090) · [基准榜单](https://openmoss.ai/Awesome-WAM/leaderboard/) |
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
| [VLA](papers/vla.md) | 如何从视觉观察与语言指令生成机器人动作 | [动作表示与生成](papers/vla.md#action-design) · [π₀ 系列](papers/vla.md#pi-series) · [训练与执行](papers/vla.md#training-and-execution) |
| [WAM 与机器人世界模型](papers/wam.md) | 如何把动作生成和预测未来观察、状态或视觉表征结合起来 | [串联](papers/wam.md#cascaded-wam) · [联合](papers/wam.md#joint-wam) · [可组合框架](papers/wam.md#multi-mode-wam) · [世界模型支持 VLA](papers/wam.md#world-model-for-vla) |

一项工作可以同时具有 VLA 和 WAM 特征。WAM 页也收录以世界模型辅助训练、推理或评测的工作。表中年份与版本以所链接来源为准，正式发表信息在确认后单列。

<a id="papers-by-embodiment"></a>

## Papers by Embodiment / 按研究对象读论文

| 研究对象 | 任务与分类 | 代表工作 |
| --- | --- | --- |
| [无人机 / UAVs](embodiments/uavs.md) | 空中语言导航、连续飞行控制、空中操作 | [AerialVLN](embodiments/uavs.md#aerialvln) · [TravelUAV](embodiments/uavs.md#traveluav) · [AIR-VLA](embodiments/uavs.md#air-vla) |
| [机械臂 / Robot Arms](embodiments/arms.md) | 单臂、双臂、跨本体策略、数据与评测 | [ACT / ALOHA](embodiments/arms.md#act) · [Diffusion Policy](embodiments/arms.md#diffusion-policy) · [DROID](embodiments/arms.md#droid) |
| [灵巧手 / Dexterous Hands](embodiments/hands.md) | 多指抓取、手内操作、触觉、遥操作、人手数据迁移 | [DexGraspNet](embodiments/hands.md#dexgraspnet) · [DexUMI](embodiments/hands.md#dexumi) · [Cross-Hand VLA](embodiments/hands.md#cross-hand-vla) |

<a id="maintenance"></a>

## Upstream Maintenance / 自动维护

[上游更新](upstream-updates.md)每周三北京时间 09:23 同步跟踪清单中的 GitHub 默认分支、Hugging Face 模型与数据修订，以及 PaperNotes 会议目录。只有内容发生变化时才提交新版快照。上游请求失败时保留上次成功的结果，失败详情见 Actions。

[自动收录](auto-papers.md)从 PaperNotes、VLA Handbook、Awesome-WAM 和 Awesome VLA for UAVs 发现候选。按 VLA、WAM、无人机、机械臂、灵巧手打标签，题名匹配到官方会议记录并找到原文后收录。暂缺会议出处或原文的候选进入待核验区。在线索引合并人工精选和已核验的自动条目。

可在 [GitHub Actions](https://github.com/galaxyxora-cloud/Awesome-Embodied-AI-Research-Groups/actions/workflows/maintain.yml) 手动运行，也可编辑 [上游跟踪清单](.github/upstreams.json) 增减来源。Push 和 Pull Request 会检查站内文件与锚点。

<a id="acknowledgments"></a>

## Acknowledgments / 致谢

- 感谢 sou350121 和 VLA Handbook 的贡献者开放中文技术资料。本项目的入门路线以及从动作建模到训练、部署的导航，参考了 [VLA Handbook](https://github.com/sou350121/VLA-Handbook/tree/main)。
- 感谢 OpenMOSS 团队和 Awesome-WAM 的贡献者维护综述、论文索引与评测入口。本项目采用其串联与联合 WAM 的分类思路，并补充了世界模型支持 VLA 的入口。[Awesome-WAM](https://github.com/OpenMOSS/Awesome-WAM) · [原始综述](https://arxiv.org/abs/2605.12090)

- 感谢 [AI Paper Notes](https://papernotes.org/) 提供按会议与主题浏览的中文导读入口。索引中的会议信息链接至对应论文集或官方会议页面。

<a id="contributing"></a>

## How to Contribute / 贡献方式

欢迎提交 Issue 或 PR。新增论文时请提供**正式标题、年份与来源版本、官方论文链接、实验对象**，用一句话说明其研究内容。新增团队时请提供**官方主页或项目页**，并链接可核对归属的代表工作。多机构合作可在代表论文和团队表交叉引用，同一工作沿用已有条目。
