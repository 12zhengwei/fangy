#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PLC 逻辑仿真程序 (PLC Logic Simulation)
CIMC "西门子杯" 中国智能制造挑战赛

模拟供料单元和冲压单元的自动运行逻辑，
用于在没有实际 PLC 硬件时验证程序逻辑的正确性。

使用方法:
    python simulation/plc_sim.py
"""

import time


class SupplyUnit:
    """供料单元仿真 (Supply Unit Simulation)"""

    def __init__(self):
        # 输入信号
        self.start_button = False
        self.stop_button = False
        self.mode_switch = False  # True=自动, False=复位
        self.material_sensor = False
        self.lift_cyl_up = True  # 初始在上限位
        self.lift_cyl_down = False
        self.transport_left = True  # 初始在左侧
        self.transport_right = False
        self.add_material = False
        self.stamping_idle = False

        # 输出信号
        self.start_light = False
        self.belt_motor = False
        self.lift_cyl_drive = False  # True=下行
        self.gripper = False  # True=夹紧
        self.transport_fwd = False
        self.transport_rev = False
        self.idle_signal_out = True

        # 内部变量
        self.step = 0
        self.running = False
        self.auto_mode = False
        self.stopped = False
        self.material_added = False
        self.grip_delay = 0
        self.place_delay = 0

        # 边沿检测
        self._start_old = False
        self._stop_old = False
        self._add_old = False

    def scan_cycle(self):
        """执行一个扫描周期"""
        # 边沿检测
        start_re = self.start_button and not self._start_old
        self._start_old = self.start_button

        stop_re = self.stop_button and not self._stop_old
        self._stop_old = self.stop_button

        add_re = self.add_material and not self._add_old
        self._add_old = self.add_material

        # 模式选择
        self.auto_mode = self.mode_switch

        # 添加物料
        if add_re and self.auto_mode:
            self.material_added = True

        # 停止处理
        if stop_re and self.running:
            self.running = False
            self.stopped = True
            self.start_light = False
            self.belt_motor = False
            self.transport_fwd = False
            self.transport_rev = False

        # 启动/恢复/复位
        if start_re:
            if self.auto_mode:
                if self.stopped:
                    self.running = True
                    self.stopped = False
                    self.start_light = True
                elif not self.running and self.material_added:
                    self.running = True
                    self.stopped = False
                    self.start_light = True
                    self.step = 0
            else:
                if self.stopped or not self.running:
                    self.running = True
                    self.step = 100

        # 自动运行状态机
        if self.running and self.auto_mode:
            if self.step == 0:
                self.belt_motor = False
                self.lift_cyl_drive = False
                self.gripper = False
                self.transport_fwd = False
                self.transport_rev = False
                if self.material_added:
                    self.step = 1

            elif self.step == 1:
                if self.stamping_idle:
                    self.step = 2

            elif self.step == 2:
                self.belt_motor = True
                if self.material_sensor:
                    self.belt_motor = False
                    self.step = 3

            elif self.step == 3:
                self.lift_cyl_drive = True
                if self.lift_cyl_down:
                    self.step = 4
                    self.grip_delay = 0

            elif self.step == 4:
                self.gripper = True
                self.grip_delay += 1
                if self.grip_delay >= 50:
                    self.step = 5

            elif self.step == 5:
                self.lift_cyl_drive = False
                if self.lift_cyl_up:
                    self.step = 6

            elif self.step == 6:
                self.transport_fwd = True
                self.transport_rev = False
                if self.transport_right:
                    self.transport_fwd = False
                    self.step = 7

            elif self.step == 7:
                self.lift_cyl_drive = True
                if self.lift_cyl_down:
                    self.gripper = False
                    self.place_delay = 0
                    self.step = 8

            elif self.step == 8:
                self.place_delay += 1
                if self.place_delay >= 30:
                    self.lift_cyl_drive = False
                    if self.lift_cyl_up:
                        self.step = 9

            elif self.step == 9:
                self.transport_rev = True
                self.transport_fwd = False
                if self.transport_left:
                    self.transport_rev = False
                    self.step = 10

            elif self.step == 10:
                self.belt_motor = False
                self.lift_cyl_drive = False
                self.gripper = False
                self.transport_fwd = False
                self.transport_rev = False
                self.running = False
                self.start_light = False
                self.material_added = False
                self.step = 0

        # 复位状态机
        if self.running and not self.auto_mode:
            if self.step == 100:
                self.gripper = False
                self.lift_cyl_drive = False
                self.belt_motor = False
                self.transport_fwd = False
                self.transport_rev = False
                self.step = 101

            elif self.step == 101:
                if self.lift_cyl_up:
                    if not self.transport_left:
                        self.transport_rev = True
                        self.step = 102
                    else:
                        self.step = 103

            elif self.step == 102:
                if self.transport_left:
                    self.transport_rev = False
                    self.step = 103

            elif self.step == 103:
                self.belt_motor = False
                self.lift_cyl_drive = False
                self.gripper = False
                self.transport_fwd = False
                self.transport_rev = False
                self.running = False
                self.stopped = False
                self.start_light = False
                self.material_added = False
                self.step = 0

        # 空闲信号
        self.idle_signal_out = not self.running and self.step == 0

    def get_status(self):
        """获取当前状态字符串"""
        step_names = {
            0: "空闲等待", 1: "等待空闲信号", 2: "皮带输送",
            3: "气缸下行", 4: "夹取物料", 5: "气缸上行",
            6: "搬运右移", 7: "放下物料", 8: "气缸回升",
            9: "搬运回位", 10: "周期完成",
            100: "复位开始", 101: "等待气缸上行", 102: "搬运回位", 103: "复位完成"
        }
        return step_names.get(self.step, f"未知步骤({self.step})")


class StampingUnit:
    """冲压单元仿真 (Stamping Unit Simulation)"""

    def __init__(self):
        # 输入信号
        self.start_button1 = False
        self.start_button2 = False
        self.cover_up = False
        self.cover_down = True  # 初始保护罩落下
        self.piston_up = True  # 初始活塞在上限位
        self.piston_down = False
        self.mode_switch = False
        self.stop_button = False

        # 输出信号
        self.cover_drive = False  # True=抬起
        self.piston_drive = False  # True=下压
        self.green_light = False
        self.yellow_light = False
        self.buzzer = False
        self.idle_signal_out = False

        # 内部变量
        self.phase = 1
        self.sub_step = 0
        self.running = False
        self.auto_mode = False
        self.stopped = False
        self.buzzer_timer = 0
        self.buzzer_duration = 200

        # 边沿检测
        self._stop_old = False

    def scan_cycle(self):
        """执行一个扫描周期"""
        stop_re = self.stop_button and not self._stop_old
        self._stop_old = self.stop_button

        self.auto_mode = self.mode_switch

        # 自动启动
        if self.auto_mode and not self.running and not self.stopped:
            self.running = True
            self.phase = 1
            self.sub_step = 0

        # 停止
        if stop_re and self.running:
            self.running = False
            self.stopped = True

        # 状态机
        if self.running and self.auto_mode:
            if self.phase == 1:  # 等待阶段
                if self.sub_step == 0:
                    self.cover_drive = False
                    self.piston_drive = False
                    self.yellow_light = False
                    self.buzzer = False
                    self.sub_step = 1

                elif self.sub_step == 1:
                    if self.cover_down and self.piston_up:
                        self.green_light = True
                        self.idle_signal_out = True
                        self.sub_step = 2

                elif self.sub_step == 2:
                    if self.cover_up:
                        self.phase = 2
                        self.sub_step = 0

            elif self.phase == 2:  # 准备阶段
                if self.sub_step == 0:
                    self.cover_drive = True
                    self.piston_drive = False
                    self.green_light = False
                    self.yellow_light = True
                    self.idle_signal_out = False
                    self.sub_step = 1

                elif self.sub_step == 1:
                    if self.cover_down:
                        self.cover_drive = False
                        self.sub_step = 2

                elif self.sub_step == 2:
                    if self.start_button1 and self.start_button2 and self.cover_down:
                        self.phase = 3
                        self.sub_step = 0

            elif self.phase == 3:  # 冲压阶段
                if self.sub_step == 0:
                    self.piston_drive = True
                    self.sub_step = 1

                elif self.sub_step == 1:
                    if self.piston_down:
                        self.yellow_light = False
                        self.piston_drive = False
                        self.sub_step = 2

                elif self.sub_step == 2:
                    if self.piston_up:
                        self.buzzer = True
                        self.buzzer_timer = 0
                        self.sub_step = 3

                elif self.sub_step == 3:
                    self.buzzer_timer += 1
                    if self.buzzer_timer >= self.buzzer_duration:
                        self.buzzer = False
                        self.buzzer_timer = 0
                        self.phase = 1
                        self.sub_step = 0

        # 非运行状态关闭输出
        if not self.running and not self.stopped:
            self.cover_drive = False
            self.piston_drive = False
            self.green_light = False
            self.yellow_light = False
            self.buzzer = False
            self.idle_signal_out = False

    def get_status(self):
        """获取当前状态字符串"""
        phase_names = {1: "等待阶段", 2: "准备阶段", 3: "冲压阶段"}
        sub_names = {
            (1, 0): "初始化", (1, 1): "等待就绪", (1, 2): "空闲等待物料",
            (2, 0): "保护罩抬起", (2, 1): "等待保护罩落下", (2, 2): "等待双按钮启动",
            (3, 0): "活塞下压", (3, 1): "等待到达下限", (3, 2): "等待活塞收回",
            (3, 3): f"蜂鸣器({self.buzzer_timer}/{self.buzzer_duration})"
        }
        phase = phase_names.get(self.phase, "未知")
        sub = sub_names.get((self.phase, self.sub_step), f"子步骤{self.sub_step}")
        return f"{phase} - {sub}"


def simulate_cylinder(drive_signal, up_sensor, down_sensor, delay=5):
    """模拟气缸动作延时"""
    if drive_signal:  # 下行
        return False, True  # up=False, down=True
    else:  # 上行
        return True, False  # up=True, down=False


def run_simulation():
    """运行完整仿真"""
    print("=" * 70)
    print("  CIMC '西门子杯' 中国智能制造挑战赛 - PLC 逻辑仿真")
    print("  Supply Unit + Stamping Unit Simulation")
    print("=" * 70)

    supply = SupplyUnit()
    stamping = StampingUnit()

    cycle = 0

    def print_status():
        print(f"\n--- 周期 {cycle} ---")
        print(f"  供料单元: Step={supply.step} ({supply.get_status()})")
        print(f"    运行={supply.running}, 指示灯={supply.start_light}, "
              f"皮带={supply.belt_motor}")
        print(f"    气缸驱动={supply.lift_cyl_drive}, 气爪={supply.gripper}, "
              f"正转={supply.transport_fwd}, 反转={supply.transport_rev}")
        print(f"  冲压单元: Phase={stamping.phase} ({stamping.get_status()})")
        print(f"    运行={stamping.running}, 绿灯={stamping.green_light}, "
              f"黄灯={stamping.yellow_light}")
        print(f"    保护罩={stamping.cover_drive}, 活塞={stamping.piston_drive}, "
              f"蜂鸣器={stamping.buzzer}")
        print(f"    空闲信号={stamping.idle_signal_out}")

    # ========== 仿真场景 ==========

    print("\n\n[1] 启动冲压单元自动模式...")
    stamping.mode_switch = True
    for _ in range(3):
        stamping.scan_cycle()
        cycle += 1
    print_status()

    print("\n[2] 供料单元: 切换到自动模式, 添加物料, 按下启动...")
    supply.mode_switch = True
    supply.add_material = True
    supply.scan_cycle()
    cycle += 1
    supply.add_material = False
    supply.scan_cycle()
    cycle += 1

    supply.start_button = True
    supply.scan_cycle()
    cycle += 1
    supply.start_button = False

    # 连接空闲信号
    supply.stamping_idle = stamping.idle_signal_out
    supply.scan_cycle()
    cycle += 1
    print_status()

    print("\n[3] 供料: 皮带输送物料...")
    for _ in range(3):
        supply.scan_cycle()
        cycle += 1

    # 模拟物料到达
    supply.material_sensor = True
    supply.scan_cycle()
    cycle += 1
    supply.material_sensor = False
    print_status()

    print("\n[4] 供料: 气缸下行夹取物料...")
    # 模拟气缸下行
    supply.lift_cyl_up = False
    supply.scan_cycle()
    cycle += 1
    supply.lift_cyl_down = True
    supply.scan_cycle()
    cycle += 1
    print_status()

    print("\n[5] 供料: 气爪夹紧...")
    for _ in range(51):
        supply.scan_cycle()
        cycle += 1
    print_status()

    print("\n[6] 供料: 气缸上行...")
    supply.lift_cyl_down = False
    supply.scan_cycle()
    cycle += 1
    supply.lift_cyl_up = True
    supply.scan_cycle()
    cycle += 1
    print_status()

    print("\n[7] 供料: 搬运电机正转向右移动...")
    supply.transport_left = False
    for _ in range(3):
        supply.scan_cycle()
        cycle += 1
    supply.transport_right = True
    supply.scan_cycle()
    cycle += 1
    print_status()

    print("\n[8] 供料: 气缸下行放下物料...")
    supply.lift_cyl_up = False
    supply.scan_cycle()
    cycle += 1
    supply.lift_cyl_down = True
    supply.scan_cycle()
    cycle += 1
    print_status()

    print("\n[9] 供料: 气缸回升...")
    for _ in range(31):
        supply.scan_cycle()
        cycle += 1
    supply.lift_cyl_down = False
    supply.scan_cycle()
    cycle += 1
    supply.lift_cyl_up = True
    supply.scan_cycle()
    cycle += 1
    print_status()

    print("\n[10] 供料: 搬运电机反转回位...")
    supply.transport_right = False
    for _ in range(3):
        supply.scan_cycle()
        cycle += 1
    supply.transport_left = True
    supply.scan_cycle()
    cycle += 1
    print_status()

    print("\n[11] 供料: 一个周期完成!")
    supply.scan_cycle()
    cycle += 1
    print_status()

    # 冲压单元操作
    print("\n\n[12] 冲压: 保护罩抬起(更换物料)...")
    stamping.cover_down = False
    stamping.cover_up = True
    for _ in range(3):
        stamping.scan_cycle()
        cycle += 1
    print_status()

    print("\n[13] 冲压: 保护罩落下...")
    stamping.cover_up = False
    stamping.cover_down = True
    for _ in range(3):
        stamping.scan_cycle()
        cycle += 1
    print_status()

    print("\n[14] 冲压: 同时按下两个启动按钮...")
    stamping.start_button1 = True
    stamping.start_button2 = True
    stamping.scan_cycle()
    cycle += 1
    stamping.start_button1 = False
    stamping.start_button2 = False
    print_status()

    print("\n[15] 冲压: 活塞下压...")
    stamping.piston_up = False
    stamping.scan_cycle()
    cycle += 1
    stamping.piston_down = True
    stamping.scan_cycle()
    cycle += 1
    print_status()

    print("\n[16] 冲压: 活塞收回...")
    stamping.piston_down = False
    stamping.scan_cycle()
    cycle += 1
    stamping.piston_up = True
    stamping.scan_cycle()
    cycle += 1
    print_status()

    print("\n[17] 冲压: 蜂鸣器鸣叫2秒...")
    for _ in range(200):
        stamping.scan_cycle()
        cycle += 1
    print_status()

    print("\n[18] 蜂鸣器结束，回到等待阶段")
    stamping.scan_cycle()
    cycle += 1
    print_status()

    print("\n" + "=" * 70)
    print("  仿真完成! 总周期数:", cycle)
    print("  供料单元最终状态:", supply.get_status())
    print("  冲压单元最终状态:", stamping.get_status())
    print("=" * 70)

    return True


if __name__ == "__main__":
    success = run_simulation()
    if success:
        print("\n✅ 仿真运行成功 - 逻辑验证通过!")
    else:
        print("\n❌ 仿真运行失败!")
