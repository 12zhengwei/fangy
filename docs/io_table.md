# I/O 地址分配表 (I/O Address Mapping Table)

> 注意：对象卡上的 I/O 地址仅为参考，可自行修改定义。  
> Note: I/O addresses on the object card are for reference and can be modified.

## 供料单元 I/O 地址 (Supply Unit I/O Addresses)

### 输入信号 (Inputs)

| 地址 (Address) | 符号名 (Symbol) | 说明 (Description) |
|---|---|---|
| I0.0 | SU_StartButton | 启动按钮 (Start Button) |
| I0.1 | SU_StopButton | 停止按钮 (Stop Button) |
| I0.2 | SU_ModeSwitch | 模式开关：0=手动/复位, 1=自动 (Mode Switch: 0=Manual/Reset, 1=Auto) |
| I0.3 | SU_MaterialSensor | 上料点物料检测传感器 (Material Sensor at Loading Point) |
| I0.4 | SU_LiftCylUp | 升降气缸上限位 (Lifting Cylinder Upper Limit) |
| I0.5 | SU_LiftCylDown | 升降气缸下限位 (Lifting Cylinder Lower Limit) |
| I0.6 | SU_TransportLeft | 搬运电机初始位置/左侧 (Transport Motor Initial/Left Position) |
| I0.7 | SU_TransportRight | 搬运电机右侧位置 (Transport Motor Right Position) |
| I1.0 | SU_AddMaterial | "添加物料"按钮 (Add Material Button) |
| I1.1 | SU_StampingIdle | 冲压单元空闲信号输入 (Stamping Unit Idle Signal Input) |

### 输出信号 (Outputs)

| 地址 (Address) | 符号名 (Symbol) | 说明 (Description) |
|---|---|---|
| Q0.0 | SU_StartLight | 启动按钮指示灯 (Start Button Indicator Light) |
| Q0.1 | SU_BeltMotor | 皮带电机 (Belt Motor / Feeding Motor) |
| Q0.2 | SU_LiftCylDrive | 升降气缸驱动：1=下行, 0=上行 (Lifting Cylinder: 1=Down, 0=Up) |
| Q0.3 | SU_Gripper | 气爪：1=夹紧, 0=松开 (Gripper: 1=Clamp, 0=Release) |
| Q0.4 | SU_TransportFwd | 搬运电机正转 (Transport Motor Forward) |
| Q0.5 | SU_TransportRev | 搬运电机反转 (Transport Motor Reverse) |
| Q0.6 | SU_IdleSignalOut | 供料单元空闲信号输出 (Supply Unit Idle Signal to Stamping) |

---

## 冲压单元 I/O 地址 (Stamping Unit I/O Addresses)

### 输入信号 (Inputs)

| 地址 (Address) | 符号名 (Symbol) | 说明 (Description) |
|---|---|---|
| I2.0 | ST_StartButton1 | 启动按钮 1 (Start Button 1) |
| I2.1 | ST_StartButton2 | 启动按钮 2 (Start Button 2) |
| I2.2 | ST_CoverUp | 保护罩抬起到位检测 (Protection Cover Up Sensor) |
| I2.3 | ST_CoverDown | 保护罩落下到位检测 (Protection Cover Down Sensor) |
| I2.4 | ST_PistonUp | 活塞上限位 (Piston Upper Limit) |
| I2.5 | ST_PistonDown | 活塞下限位 (Piston Lower Limit) |
| I2.6 | ST_ModeSwitch | 模式开关：0=手动, 1=自动 (Mode Switch: 0=Manual, 1=Auto) |
| I2.7 | ST_StopButton | 停止按钮 (Stop Button) |

### 输出信号 (Outputs)

| 地址 (Address) | 符号名 (Symbol) | 说明 (Description) |
|---|---|---|
| Q2.0 | ST_CoverDrive | 保护罩驱动：1=抬起, 0=落下 (Cover: 1=Up, 0=Down) |
| Q2.1 | ST_PistonDrive | 活塞驱动：1=下压, 0=收回 (Piston: 1=Down/Press, 0=Retract) |
| Q2.2 | ST_GreenLight | 绿灯 (Green Light - Idle/Waiting) |
| Q2.3 | ST_YellowLight | 黄灯 (Yellow Light - Preparation) |
| Q2.4 | ST_Buzzer | 蜂鸣器 (Buzzer) |
| Q2.5 | ST_IdleSignalOut | 空闲信号输出至供料单元 (Idle Signal to Supply Unit) |

---

## 内部标志位 M 地址 (Internal Marker Addresses)

| 地址 (Address) | 符号名 (Symbol) | 说明 (Description) |
|---|---|---|
| M0.0 | SU_Running | 供料单元运行标志 (Supply Unit Running Flag) |
| M0.1 | SU_AutoMode | 供料单元自动模式 (Supply Unit Auto Mode) |
| M0.2 | SU_ResetMode | 供料单元复位模式 (Supply Unit Reset Mode) |
| M0.3 | SU_MaterialAdded | 物料已添加标志 (Material Added Flag) |
| M0.4 | SU_Stopped | 供料单元停止标志 (Supply Unit Stopped Flag) |
| M1.0 | ST_Running | 冲压单元运行标志 (Stamping Unit Running Flag) |
| M1.1 | ST_AutoMode | 冲压单元自动模式 (Stamping Unit Auto Mode) |
| M10.0 | SU_Step0 | 供料单元步骤0 (Supply Unit Step 0) |
| M10.1 | SU_Step1 | 供料单元步骤1 (Supply Unit Step 1) |
| M10.2 | SU_Step2 | 供料单元步骤2 (Supply Unit Step 2) |
| M10.3 | SU_Step3 | 供料单元步骤3 (Supply Unit Step 3) |
| M10.4 | SU_Step4 | 供料单元步骤4 (Supply Unit Step 4) |
| M10.5 | SU_Step5 | 供料单元步骤5 (Supply Unit Step 5) |
| M10.6 | SU_Step6 | 供料单元步骤6 (Supply Unit Step 6) |
| M10.7 | SU_Step7 | 供料单元步骤7 (Supply Unit Step 7) |
| M11.0 | SU_Step8 | 供料单元步骤8 (Supply Unit Step 8) |
| M11.1 | SU_Step9 | 供料单元步骤9 (Supply Unit Step 9) |
| M20.0 | ST_Phase_Wait | 冲压等待阶段 (Stamping Waiting Phase) |
| M20.1 | ST_Phase_Prep | 冲压准备阶段 (Stamping Preparation Phase) |
| M20.2 | ST_Phase_Stamp | 冲压冲压阶段 (Stamping Press Phase) |
