# Pretrained Models and Baselines

*预训练权重与基线*

[Back to README](README.md) · [Conference papers](conference-papers.md) · [Data and benchmarks](resources.md) · [VLA](papers/vla.md) · [WAM](papers/wam.md)

*[返回目录](README.md) · [顶会论文](conference-papers.md) · [数据与基准](resources.md) · [VLA](papers/vla.md) · [WAM](papers/wam.md)*

[Foundation checkpoints](#foundation-checkpoints) · [Checkpoints by benchmark](#benchmark-checkpoints) · [World models and components](#world-model-checkpoints)

*[基础权重](#foundation-checkpoints) · [按评测找权重](#benchmark-checkpoints) · [世界模型与组件](#world-model-checkpoints)*

Follow the authors' and maintainers' model cards and reproduction guides. **Foundation checkpoints** are starting points for new tasks. **Task checkpoints** are fine-tuned on the named dataset or suite. For world models and inverse dynamics, check the role described in the model card.

*这里以作者或维护方发布的模型卡和复现文档为下载入口。**基础权重**可用于适配新任务。**任务权重**已经在所列数据或套件上微调，可用于同一协议的复现。世界模型和逆动力学组件的用途见各自模型卡。*

<a id="foundation-checkpoints"></a>

## Foundation Checkpoints

*基础权重*

| Model<br><sub>模型</sub> | Type<br><sub>类型</sub> | Checkpoints and scope<br><sub>权重入口与适用范围</sub> |
| --- | --- | --- |
| [OpenVLA-7B](papers/vla.md#openvla) | Generalist VLA<br><sub>通用 VLA</sub> | [Author checkpoints](https://huggingface.co/openvla/openvla-7b) · Built on Open X-Embodiment. A starting point for adapting token-based robot-arm policies.<br><sub>[作者权重](https://huggingface.co/openvla/openvla-7b) · 基于 Open X-Embodiment，适合作为机械臂动作 token 策略的微调起点。</sub> |
| [Octo Base 1.5](papers/vla.md#octo) | Generalist robot policy<br><sub>通用机器人策略</sub> | [Author checkpoints](https://huggingface.co/rail-berkeley/octo-base-1.5) · Supports language or goal images under the official input specification.<br><sub>[作者权重](https://huggingface.co/rail-berkeley/octo-base-1.5) · 对照官方输入规格，可接语言或目标图像。</sub> |
| [π₀ / π₀-FAST / π₀.₅](papers/vla.md#pi-series) | Flow-matching and discrete-token VLAs<br><sub>流匹配与离散 token VLA</sub> | [openpi checkpoint list](https://github.com/Physical-Intelligence/openpi#model-checkpoints) · Foundation checkpoints: pi0_base, pi0_fast_base, and pi05_base.<br><sub>[openpi 权重表](https://github.com/Physical-Intelligence/openpi#model-checkpoints) · 基础检查点为 `pi0_base`、`pi0_fast_base`、`pi05_base`。</sub> |
| [RDT-1B](papers/vla.md#rdt) | Bimanual diffusion policy<br><sub>双臂扩散策略</sub> | [Author checkpoints](https://huggingface.co/robotics-diffusion-transformer/rdt-1b) · Adapt to bimanual manipulation using the supplied embodiment configurations.<br><sub>[作者权重](https://huggingface.co/robotics-diffusion-transformer/rdt-1b) · 双臂机器人操作，使用项目提供的本体配置适配。</sub> |
| [X-VLA](conference-papers.md#conf-x-vla) | Cross-embodiment VLA<br><sub>跨本体 VLA</sub> | [LeRobot foundation checkpoint](https://huggingface.co/lerobot/xvla-base) · Use the embodiment-domain configuration in the model documentation.<br><sub>[LeRobot 基础权重](https://huggingface.co/lerobot/xvla-base) · 适配时对照模型文档的本体域配置。</sub> |
| [SmolVLA](papers/vla.md#smolvla) | Lightweight VLA<br><sub>轻量 VLA</sub> | [LeRobot foundation checkpoint](https://huggingface.co/lerobot/smolvla_base) · Fine-tune on LeRobot datasets.<br><sub>[LeRobot 基础权重](https://huggingface.co/lerobot/smolvla_base) · 可在 LeRobot 数据上微调。</sub> |
| [GO-1](embodiments/arms.md#agibot-world) | Manipulation foundation policy<br><sub>操作基础策略</sub> | [GO-1](https://huggingface.co/agibot-world/GO-1) · [GO-1 Air](https://huggingface.co/agibot-world/GO-1-Air) · Both use AgiBot World data. The Air variant removes the latent planner.<br><sub>[GO-1](https://huggingface.co/agibot-world/GO-1) · [GO-1 Air](https://huggingface.co/agibot-world/GO-1-Air) · 两者均使用 AgiBot World 数据，Air 版本移除了潜在规划器。</sub> |
| [GR00T N1.5](papers/vla.md#groot) | Humanoid and multi-embodiment VLA<br><sub>人形与多本体 VLA</sub> | [NVIDIA checkpoint](https://huggingface.co/nvidia/GR00T-N1.5-3B) · Use the robot embodiment configuration for the matching Isaac GR00T release.<br><sub>[NVIDIA 权重](https://huggingface.co/nvidia/GR00T-N1.5-3B) · 对照 Isaac GR00T 对应版本的机器人本体配置。</sub> |
| [UniDex](embodiments/hands.md#unidex) | Multi-finger hand control<br><sub>多指手控制</sub> | [Author checkpoints and assets](https://huggingface.co/UniDex-ai/UniDex) · Provides checkpoints for follow-up fine-tuning.<br><sub>[作者权重及资产](https://huggingface.co/UniDex-ai/UniDex) · 提供用于后续微调的检查点。</sub> |
| [LingBot-VA](papers/wam.md#lingbot-va) | Joint video–action model<br><sub>联合视频–动作模型</sub> | [Foundation checkpoints](https://huggingface.co/robbyant/lingbot-va-base) · For joint video and action post-training.<br><sub>[基础权重](https://huggingface.co/robbyant/lingbot-va-base) · 面向视频与动作的联合后训练。</sub> |

<a id="benchmark-checkpoints"></a>

## Task and Benchmark Checkpoints

*按评测找权重*

| Suite or dataset<br><sub>套件或数据</sub> | Released policy checkpoints<br><sub>发布的策略权重</sub> | What to match<br><sub>使用时核对</sub> |
| --- | --- | --- |
| [LIBERO](resources.md#libero-data) | [OpenVLA-OFT checkpoints for all suites](https://github.com/moojink/openvla-oft/blob/main/LIBERO.md) · [π₀.₅-LIBERO](https://github.com/Physical-Intelligence/openpi/tree/main/examples/libero) · [Cosmos Policy–LIBERO](https://huggingface.co/nvidia/Cosmos-Policy-LIBERO-Predict2-2B) · [X-VLA–LIBERO](https://huggingface.co/lerobot/xvla-libero)<br><sub>[OpenVLA-OFT 所有套件权重](https://github.com/moojink/openvla-oft/blob/main/LIBERO.md) · [π₀.₅-LIBERO](https://github.com/Physical-Intelligence/openpi/tree/main/examples/libero) · [Cosmos Policy–LIBERO](https://huggingface.co/nvidia/Cosmos-Policy-LIBERO-Predict2-2B) · [X-VLA–LIBERO](https://huggingface.co/lerobot/xvla-libero)</sub> | OpenVLA-OFT provides separate Spatial, Object, Goal, and LIBERO-10 checkpoints and a joint checkpoint. Record the evaluation suite and fine-tuning data.<br><sub>OpenVLA-OFT 提供 Spatial、Object、Goal、LIBERO-10 的单套件权重和联合权重。记录评测用套件和微调数据。</sub> |
| [LIBERO-Long](resources.md#libero-data) | [LingBot-VA LIBERO-Long](https://huggingface.co/robbyant/lingbot-va-posttrain-libero-long) · [OpenWAM VTA LIBERO-10](https://huggingface.co/OpenWAM-Stanford/OpenWAM-VTA-LIBERO10) | Record the project's Long or LIBERO-10 naming, demonstration conversion, and evaluation protocol.<br><sub>记录项目采用的 Long／LIBERO-10 命名、示范转换和运行协议。</sub> |
| [RoboTwin 2.0](resources.md#robotwin-data) | [LingBot-VA RoboTwin](https://huggingface.co/robbyant/lingbot-va-posttrain-robotwin) | Match the tasks, data cleaning, and randomization settings.<br><sub>对齐任务、清洗与随机化设定。</sub> |
| [DROID](resources.md#droid-data) | [openpi DROID checkpoints and examples](https://github.com/Physical-Intelligence/openpi/tree/main/examples/droid)<br><sub>[openpi DROID 权重和示例](https://github.com/Physical-Intelligence/openpi/tree/main/examples/droid)</sub> | Match the real robot setup, views, and action normalization.<br><sub>对齐真机配置、视角及动作归一化。</sub> |
| [RoboCasa](resources.md#robocasa-bench) | [Cosmos Policy–RoboCasa](https://huggingface.co/nvidia/Cosmos-Policy-RoboCasa-Predict2-2B) | Use the task set and simulation configuration listed by the authors.<br><sub>采用作者文档所列任务和仿真配置。</sub> |
| [ALOHA simulation](resources.md#aloha-data)<br><sub>[ALOHA 仿真](resources.md#aloha-data)</sub> | [ACT · Transfer Cube Human](https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human) | Task checkpoint for transferring a cube between two arms.<br><sub>双臂移交方块任务的任务权重。</sub> |
| [PushT](resources.md#pusht-data) | [Diffusion Policy · PushT](https://huggingface.co/lerobot/diffusion_pusht) | Record the PushT observations and dataset version.<br><sub>记录 PushT 的观测模式与数据版本。</sub> |
| [CityNav](resources.md#citynav-data) | [Author navigation baselines](https://github.com/water-cookie/citynav#pretrained-models)<br><sub>[作者提供的导航基线](https://github.com/water-cookie/citynav#pretrained-models)</sub> | Check the geographic scenes and validation split before comparing results.<br><sub>对照地理场景和验证划分核对比较口径。</sub> |

<a id="world-model-checkpoints"></a>

## World Models and Components

*世界模型与组件*

| Component<br><sub>组件</sub> | Checkpoints<br><sub>权重入口</sub> | Role<br><sub>角色</sub> |
| --- | --- | --- |
| [OpenWAM](papers/wam.md#openwam) | [Video-pretrained backbone](https://huggingface.co/OpenWAM-Stanford/OpenWAM-Pretraining) · [Inverse-dynamics checkpoint](https://huggingface.co/OpenWAM-Stanford/OpenWAM-IDM-Mixed-CF64k)<br><sub>[视频预训练骨干](https://huggingface.co/OpenWAM-Stanford/OpenWAM-Pretraining) · [逆动力学权重](https://huggingface.co/OpenWAM-Stanford/OpenWAM-IDM-Mixed-CF64k)</sub> | Separate components for future robot-video prediction and action inference. Use the corresponding video-then-action configuration to evaluate the complete policy.<br><sub>未来机器人视频预测与动作推断的独立组件。评测端到端策略时选用对应的 VTA 策略配置。</sub> |
| [Cosmos Policy](papers/wam.md#cosmos-policy) | [NVIDIA model and training data collection](https://huggingface.co/collections/nvidia/cosmos-policy)<br><sub>[NVIDIA 模型和训练数据集合](https://huggingface.co/collections/nvidia/cosmos-policy)</sub> | The collection includes ALOHA, LIBERO, and RoboCasa policies and training data, with ALOHA planning checkpoints.<br><sub>同一官方集合列出 ALOHA、LIBERO、RoboCasa 的策略与训练数据，也包含 ALOHA 规划权重。</sub> |

For reproducibility, record the **checkpoint revision, dataset version, training split, action interface, execution horizon, and evaluation protocol**. Check the model card's license and terms before using a dataset or checkpoint as a baseline.

*复现结果可记录**权重版本或修订号、数据版本、训练划分、动作接口、执行步长与评测协议**。先核对模型卡的许可及使用条件，再将对应的数据或权重作为基线。*
