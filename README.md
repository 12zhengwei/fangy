# CIMC "西门子杯" 中国智能制造挑战赛 - PLC 自动化控制项目

## 项目概述 (Project Overview)

本项目为 CIMC "西门子杯" 中国智能制造挑战赛的 PLC 程序代码和操作文档，包含：

- **任务二**：供料单元自动运行功能 (Supply Unit Automatic Operation)
- **任务三**：冲压单元自动运行功能 (Stamping Unit Automatic Operation)

使用 Siemens S7-1200/S7-1500 PLC，通过 TIA Portal 进行编程。

## 项目结构 (Project Structure)

```
fangy/
├── README.md                              ← 本文件：项目概述
├── docs/                                  ← 文档目录
│   ├── operation_guide.md                 ← 操作运行步骤指南（从头到尾）
│   ├── io_table.md                        ← I/O 地址分配表
│   └── program_structure.md               ← 程序结构和状态机说明
├── src/                                   ← PLC 程序源代码
│   ├── main/
│   │   └── OB1_Main.scl                   ← 主程序 OB1
│   ├── supply_unit/
│   │   └── FB_SupplyUnit.scl              ← 供料单元功能块 FB1
│   ├── stamping_unit/
│   │   └── FB_StampingUnit.scl            ← 冲压单元功能块 FB2
│   ├── global_db/
│   │   └── DB_Global.scl                  ← 全局数据块 DB10
│   └── plc_tags/
│       └── PLC_Tags.csv                   ← PLC 变量表（可导入TIA Portal）
└── simulation/
    └── plc_sim.py                         ← Python 仿真程序（逻辑验证）
```

## 快速开始 (Quick Start)

### 方法一：使用 TIA Portal（实际 PLC 开发）

1. 📖 阅读 [操作运行步骤指南](docs/operation_guide.md) - **从头到尾的完整步骤**
2. 📋 参考 [I/O 地址分配表](docs/io_table.md) 配置变量
3. 📐 了解 [程序结构](docs/program_structure.md) 中的状态机设计
4. 💻 将 `src/` 目录下的 SCL 代码复制到 TIA Portal 中
5. 🔧 编译、下载、调试

### 方法二：使用 Python 仿真（无硬件验证逻辑）

```bash
python simulation/plc_sim.py
```

## 任务说明 (Task Description)

### 任务二：供料单元自动运行功能

当设备处于初始状态时，将模式旋钮选择为自动，点击"添加物料"按钮放入物料，
点动启动按钮，按钮指示灯点亮。系统自动完成以下流程：

1. 检测冲压单元空闲信号 → 皮带电机驱动输送物料
2. 物料到达上料点 → 升降气缸下行 → 气爪夹取物料
3. 升降气缸上行 → 搬运电机正转向右侧移动
4. 到达右侧 → 升降气缸下行 → 气爪松开放下物料
5. 升降气缸上行 → 搬运电机反转回到初始位置
6. 回到初始状态，指示灯熄灭

支持功能：**启动/停止/恢复/复位**

### 任务三：冲压单元自动运行功能

冲压机共有三个工作阶段：

1. **等待阶段**：保护罩落下，活塞收回，绿灯常亮，给供料单元发出空闲信号
2. **准备阶段**：保护罩抬起，更换物料，黄灯亮起，绿灯熄灭，空闲信号消失
3. **冲压阶段**：保护罩落下后按下两个启动按钮，活塞下压→收回，蜂鸣器鸣叫2秒，进入等待状态

## 编程语言 (Programming Language)

- **SCL** (Structured Control Language) - Siemens 结构化控制语言
- 符合 IEC 61131-3 标准
- 可在 TIA Portal V16+ 中直接使用

## 注意事项 (Notes)

- I/O 地址仅为参考，可根据实际硬件自行修改
- 定时器参数（如蜂鸣器2秒）基于10ms扫描周期，如周期不同请调整
- 仿真程序仅验证逻辑正确性，不模拟真实时序