# 多语言语音智能客服系统

本目录包含项目完整源码、FunASR 本地源码依赖、Qwen3 tokenizer 资源和训练/评测脚本。模型检查点和 FLEURS 音频语料在提交包的其他目录中单独提供。

## 功能与范围

- 中文、德语、英语、芬兰语、法语、意大利语、荷兰语、波兰语、葡萄牙语、俄语、西班牙语和瑞典语语音转写
- 中文、英语和德语界面
- 本地关键字意图识别、演示知识库回复和模拟订单卡片
- 本地 HTTP 服务，默认地址为 `http://127.0.0.1:8765/`

客服意图分类和回复使用规则及固定演示内容，没有连接真实订单服务，也没有调用生成式客服模型。会话上下文保存在服务进程内存中。

## 环境

项目在 Windows、Python 3.10.22、PyTorch 2.7.0+cu128、FunASR 1.4.29 和 NVIDIA GeForce RTX 4060 Laptop GPU 环境中训练和评测。运行设备的 PyTorch/CUDA 组合应与本机驱动匹配。CPU 可启动服务，但语音推理速度会不同。

先安装适配本机的 PyTorch，再运行：

```powershell
python -m pip install -r .\requirements.txt
```

## 部署

从提交包 `03_模型微调产物\微调后模型` 复制 `model.pt`、`config.yaml`、`configuration.json` 和 `multilingual.tiktoken` 到本目录 `models\funasr_nano_asr\`。Qwen3 tokenizer 已在 `assets\qwen3-0.6b\`。

```powershell
.\scripts\start_app.ps1 -Python 'C:\path\to\python.exe'
```

浏览器打开 `http://127.0.0.1:8765/`。首次语音请求会加载模型。

## 训练与评测

提交包的 `02_多语种语音数据\data\fleurs_asr_official\` 可复制到本目录 `data\fleurs_asr_official\`。生成训练清单：

```powershell
python .\scripts\prepare_asr_data.py
```

训练脚本默认以 `models\funasr_nano_asr\model.pt` 为初始化检查点。若复现实验，请先用提交包 `03_模型微调产物\微调前初始化检查点\model.pt` 替换该文件，然后执行：

```powershell
python .\scripts\train_asr.py --epochs 20 --batch-size 1500
python .\scripts\evaluate_asr.py
```

官方 FLEURS 语料修订号、许可和抽样情况见数据目录说明。GitHub 仓库不保存体积较大的语音数据与模型检查点。

## Included project assets

- The selected 12-language FLEURS subset and its transcript metadata are in `data/fleurs_asr_official/`. WAV files use Git LFS.
- The baseline and fine-tuned FunASR Nano checkpoints are in `models/funasr_nano_asr/` and use Git LFS.
- The training log and evaluation summary are in `outputs/funasr_nano_fleurs/`.
- The project report is in `project_report/`.

Run `git lfs pull` after cloning to retrieve the WAV files and checkpoints.
