# Pretrained Models & Baselines / 预训练权重与基线

[返回目录](README.md) · [顶会论文](conference-papers.md) · [数据与基准](resources.md) · [VLA](papers/vla.md) · [WAM](papers/wam.md)

[基础权重](#foundation-checkpoints) · [按评测找权重](#benchmark-checkpoints) · [世界模型与组件](#world-model-checkpoints)

这里以作者或维护方发布的模型卡和复现文档为下载入口。**基础权重**可用于适配新任务。**任务权重**已经在所列数据或套件上微调，可用于同一协议的复现。世界模型和逆动力学组件的用途见各自模型卡。

<a id="foundation-checkpoints"></a>

## 基础权重 / Foundation Checkpoints

| 模型 | 类型 | 权重入口与适用范围 |
| --- | --- | --- |
| [OpenVLA-7B](papers/vla.md#openvla) | 通用 VLA | [作者权重](https://huggingface.co/openvla/openvla-7b) · 基于 Open X-Embodiment，适合作为机械臂动作 token 策略的微调起点。 |
| [Octo Base 1.5](papers/vla.md#octo) | 通用机器人策略 | [作者权重](https://huggingface.co/rail-berkeley/octo-base-1.5) · 对照官方输入规格，可接语言或目标图像。 |
| [π₀ / π₀-FAST / π₀.₅](papers/vla.md#pi-series) | 流匹配与离散 token VLA | [openpi 权重表](https://github.com/Physical-Intelligence/openpi#model-checkpoints) · 基础检查点为 `pi0_base`、`pi0_fast_base`、`pi05_base`。 |
| [RDT-1B](papers/vla.md#rdt) | 双臂扩散策略 | [作者权重](https://huggingface.co/robotics-diffusion-transformer/rdt-1b) · 双臂机器人操作，使用项目提供的本体配置适配。 |
| [X-VLA](conference-papers.md#conf-x-vla) | 跨本体 VLA | [LeRobot 基础权重](https://huggingface.co/lerobot/xvla-base) · 适配时对照模型文档的本体域配置。 |
| [SmolVLA](papers/vla.md#smolvla) | 轻量 VLA | [LeRobot 基础权重](https://huggingface.co/lerobot/smolvla_base) · 可在 LeRobot 数据上微调。 |
| [GO-1](embodiments/arms.md#agibot-world) | 操作基础策略 | [GO-1](https://huggingface.co/agibot-world/GO-1) · [GO-1 Air](https://huggingface.co/agibot-world/GO-1-Air) · 两者均使用 AgiBot World 数据，Air 版本移除了潜在规划器。 |
| [GR00T N1.5](papers/vla.md#groot) | 人形与多本体 VLA | [NVIDIA 权重](https://huggingface.co/nvidia/GR00T-N1.5-3B) · 对照 Isaac GR00T 对应版本的机器人本体配置。 |
| [UniDex](embodiments/hands.md#unidex) | 多指手控制 | [作者权重及资产](https://huggingface.co/UniDex-ai/UniDex) · 提供用于后续微调的检查点。 |
| [LingBot-VA](papers/wam.md#lingbot-va) | 联合视频–动作模型 | [基础权重](https://huggingface.co/robbyant/lingbot-va-base) · 面向视频与动作的联合后训练。 |

<a id="benchmark-checkpoints"></a>

## 按评测找权重 / Task & Benchmark Checkpoints

| 套件或数据 | 发布的策略权重 | 使用时核对 |
| --- | --- | --- |
| [LIBERO](resources.md#libero-data) | [OpenVLA-OFT 所有套件权重](https://github.com/moojink/openvla-oft/blob/main/LIBERO.md) · [π₀.₅-LIBERO](https://github.com/Physical-Intelligence/openpi/tree/main/examples/libero) · [Cosmos Policy–LIBERO](https://huggingface.co/nvidia/Cosmos-Policy-LIBERO-Predict2-2B) · [X-VLA–LIBERO](https://huggingface.co/lerobot/xvla-libero) | OpenVLA-OFT 提供 Spatial、Object、Goal、LIBERO-10 的单套件权重和联合权重。记录评测用套件和微调数据。 |
| [LIBERO-Long](resources.md#libero-data) | [LingBot-VA LIBERO-Long](https://huggingface.co/robbyant/lingbot-va-posttrain-libero-long) · [OpenWAM VTA LIBERO-10](https://huggingface.co/OpenWAM-Stanford/OpenWAM-VTA-LIBERO10) | 记录项目采用的 Long／LIBERO-10 命名、示范转换和运行协议。 |
| [RoboTwin 2.0](resources.md#robotwin-data) | [LingBot-VA RoboTwin](https://huggingface.co/robbyant/lingbot-va-posttrain-robotwin) | 对齐任务、清洗与随机化设定。 |
| [DROID](resources.md#droid-data) | [openpi DROID 权重和示例](https://github.com/Physical-Intelligence/openpi/tree/main/examples/droid) | 对齐真机配置、视角及动作归一化。 |
| [RoboCasa](resources.md#robocasa-bench) | [Cosmos Policy–RoboCasa](https://huggingface.co/nvidia/Cosmos-Policy-RoboCasa-Predict2-2B) | 采用作者文档所列任务和仿真配置。 |
| [ALOHA 仿真](resources.md#aloha-data) | [ACT · Transfer Cube Human](https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human) | 双臂移交方块任务的任务权重。 |
| [PushT](resources.md#pusht-data) | [Diffusion Policy · PushT](https://huggingface.co/lerobot/diffusion_pusht) | 记录 PushT 的观测模式与数据版本。 |
| [CityNav](resources.md#citynav-data) | [作者提供的导航基线](https://github.com/water-cookie/citynav#pretrained-models) | 对照地理场景和验证划分核对比较口径。 |

<a id="world-model-checkpoints"></a>

## 世界模型与组件 / World Models & Components

| 组件 | 权重入口 | 角色 |
| --- | --- | --- |
| [OpenWAM](papers/wam.md#openwam) | [视频预训练骨干](https://huggingface.co/OpenWAM-Stanford/OpenWAM-Pretraining) · [逆动力学权重](https://huggingface.co/OpenWAM-Stanford/OpenWAM-IDM-Mixed-CF64k) | 未来机器人视频预测与动作推断的独立组件。评测端到端策略时选用对应的 VTA 策略配置。 |
| [Cosmos Policy](papers/wam.md#cosmos-policy) | [NVIDIA 模型和训练数据集合](https://huggingface.co/collections/nvidia/cosmos-policy) | 同一官方集合列出 ALOHA、LIBERO、RoboCasa 的策略与训练数据，也包含 ALOHA 规划权重。 |

复现结果可记录**权重版本或修订号、数据版本、训练划分、动作接口、执行步长与评测协议**。先核对模型卡的许可及使用条件，再将对应的数据或权重作为基线。
