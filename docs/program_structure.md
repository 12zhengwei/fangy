# 程序结构说明 (Program Structure)

## 开发环境 (Development Environment)

- **PLC 型号**: Siemens S7-1200 / S7-1500
- **编程软件**: TIA Portal V16 或更高版本
- **编程语言**: SCL (Structured Control Language / 结构化控制语言)

## 程序块概览 (Program Block Overview)

```
OB1_Main (主程序 / Main Program)
├── FB1_SupplyUnit (供料单元功能块 / Supply Unit Function Block)
│   └── DB1_Supply (供料单元数据块 / Supply Unit Instance DB)
├── FB2_StampingUnit (冲压单元功能块 / Stamping Unit Function Block)
│   └── DB2_Stamping (冲压单元数据块 / Stamping Unit Instance DB)
└── DB10_Global (全局数据块 / Global Data Block)
```

## 程序块详细说明 (Block Description)

### OB1 - 主组织块 (Main Organization Block)
- **文件**: `src/main/OB1_Main.scl`
- **功能**: 程序主入口，周期性调用各功能块
- **调用关系**: 调用 FB1 和 FB2

### FB1 - 供料单元功能块 (Supply Unit Function Block)
- **文件**: `src/supply_unit/FB_SupplyUnit.scl`
- **实例DB**: DB1_Supply
- **功能**: 实现任务二的全部功能
  - 自动运行模式切换
  - 皮带电机控制
  - 升降气缸控制
  - 气爪夹取/释放控制
  - 搬运电机正反转控制
  - 启动/停止逻辑
  - 复位功能

### FB2 - 冲压单元功能块 (Stamping Unit Function Block)
- **文件**: `src/stamping_unit/FB_StampingUnit.scl`
- **实例DB**: DB2_Stamping
- **功能**: 实现任务三的全部功能
  - 等待阶段（绿灯、空闲信号）
  - 准备阶段（更换物料、黄灯）
  - 冲压阶段（活塞控制、蜂鸣器）

### DB10 - 全局数据块 (Global Data Block)
- **文件**: `src/global_db/DB_Global.scl`
- **功能**: 存储供料单元与冲压单元之间的通信信号

## 状态机设计 (State Machine Design)

### 供料单元状态流程 (Supply Unit State Flow)

```
┌─────────────┐
│  Step 0:    │   ← 初始化/等待启动
│  空闲等待    │
└──────┬──────┘
       │ 启动按钮 + 自动模式 + 物料已添加
       ▼
┌─────────────┐
│  Step 1:    │   ← 等待冲压单元空闲信号
│  等待空闲    │
└──────┬──────┘
       │ 收到空闲信号
       ▼
┌─────────────┐
│  Step 2:    │   ← 皮带电机运转
│  输送物料    │
└──────┬──────┘
       │ 物料到达上料点
       ▼
┌─────────────┐
│  Step 3:    │   ← 升降气缸下行
│  气缸下行    │
└──────┬──────┘
       │ 气缸到达下限位
       ▼
┌─────────────┐
│  Step 4:    │   ← 气爪夹紧
│  夹取物料    │
└──────┬──────┘
       │ 夹紧完成
       ▼
┌─────────────┐
│  Step 5:    │   ← 升降气缸上行
│  气缸上行    │
└──────┬──────┘
       │ 气缸到达上限位
       ▼
┌─────────────┐
│  Step 6:    │   ← 搬运电机正转
│  搬运右移    │
└──────┬──────┘
       │ 到达右侧位置
       ▼
┌─────────────┐
│  Step 7:    │   ← 升降气缸下行 + 气爪松开
│  放下物料    │
└──────┬──────┘
       │ 物料放下完成
       ▼
┌─────────────┐
│  Step 8:    │   ← 升降气缸上行
│  气缸回升    │
└──────┬──────┘
       │ 气缸到达上限位
       ▼
┌─────────────┐
│  Step 9:    │   ← 搬运电机反转
│  搬运回位    │
└──────┬──────┘
       │ 到达初始位置
       ▼
       回到 Step 0
```

### 冲压单元状态流程 (Stamping Unit State Flow)

```
┌─────────────────┐
│  Phase 1:       │   ← 保护罩落下，活塞收回
│  等待阶段        │      绿灯亮，空闲信号
│  (Waiting)      │
└────────┬────────┘
         │ 保护罩抬起（更换物料）
         ▼
┌─────────────────┐
│  Phase 2:       │   ← 保护罩抬起，更换物料
│  准备阶段        │      黄灯亮，绿灯灭
│  (Preparation)  │
└────────┬────────┘
         │ 保护罩落下 + 两个启动按钮
         ▼
┌─────────────────┐
│  Phase 3:       │   ← 活塞下压，检测下限位
│  冲压阶段        │      活塞收回，蜂鸣器 2S
│  (Stamping)     │
└────────┬────────┘
         │ 蜂鸣器结束
         ▼
         回到 Phase 1 (等待阶段)
```

## 信号交互 (Inter-Unit Communication)

```
供料单元                        冲压单元
┌──────────┐                ┌──────────┐
│          │  空闲信号       │          │
│          │ ◄────────────  │  Q2.5    │
│  I1.1    │                │          │
│          │                │          │
│          │  空闲信号       │          │
│  Q0.6   │ ────────────►  │          │
│          │                │          │
└──────────┘                └──────────┘
```
