import numpy as np
from typing import List
from .grid import WorldGrid
from .particle import Particle, HadronSand, LeptonFlow, NoemaPrime

class SimulationEngine:
    """
    Chrysalis 引擎核心循环
    协调 Layer 0 和 Layer 1 的交互。
    """
    def __init__(self, grid: WorldGrid):
        self.grid = grid
        self.particles: List[Particle] = []
        self.global_tick_rate = 1.0

    def add_particle(self, particle: Particle):
        self.particles.append(particle)

    def step(self, dt: float):
        """执行一个模拟步长"""
        
        # 1. 清空上一帧的场叠加态 (Layer 0)
        self.grid.clear_fields()
        
        # 2. 粒子第一阶段更新：广播属性到场
        for p in self.particles:
            if p.is_active:
                if isinstance(p, HadronSand):
                    self.grid.update_curvature(p.position, p.mass)
                # NoemaPrime 也会对场产生微弱影响，或者被场影响其运动
                # 这里简化为只受场影响，不广播场
        
        # 3. 粒子第二阶段更新：根据场更新状态 (测地线运动)
        # 包含时间膨胀逻辑
        for p in self.particles:
            if p.is_active:
                curvature = self.grid.get_curvature_at(p.position)
                # 时间膨胀公式: TickRate_local = TickRate_global * (1 - Curvature_factor)
                # 简化 Curvature_factor 为 curvature / (1 + curvature) 保证在 [0,1)
                curvature_factor = curvature / (1.0 + curvature)
                local_dt = dt * (1.0 - curvature_factor)
                
                p.update(local_dt, self.grid)

        # 4. 粒子间碰撞与交互 (MVP 简化版)
        self.handle_interactions()

        # 5. 清理不活跃粒子
        self.particles = [p for p in self.particles if p.is_active]

    def handle_interactions(self):
        """
        处理 Layer 1 粒子间交互 (聚合与能量交换, 诺亚元捕获)
        """
        hadrons = [p for p in self.particles if isinstance(p, HadronSand) and p.is_active and not p.is_aggregated]
        leptons = [p for p in self.particles if isinstance(p, LeptonFlow) and p.is_active]
        noemas = [p for p in self.particles if isinstance(p, NoemaPrime) and p.is_active and not p.is_captured]
        
        # 处理轻子流撞击强子沙
        for l in leptons:
            for h in hadrons:
                dist = np.linalg.norm(l.position - h.position)
                if dist < self.grid.voxel_size:
                    idx = self.grid.get_voxel_index(h.position)
                    self.grid.thermal_energy[idx] += l.energy
                    l.is_active = False
                    break
        
        # 处理强子沙捕获诺亚元
        for n in noemas:
            for h in hadrons:
                dist = np.linalg.norm(n.position - h.position)
                if dist < self.grid.voxel_size * 0.5 and h.captured_noema is None:
                    h.captured_noema = n
                    n.is_captured = True
                    n.is_active = False
                    break

        # 处理强子沙聚合
        # 遍历所有活跃且未聚合的强子沙，尝试进行聚合
        for i, h1 in enumerate(hadrons):
            if not h1.is_active or h1.is_aggregated: continue
            for j, h2 in enumerate(hadrons):
                if i == j or not h2.is_active or h2.is_aggregated: continue
                
                dist = np.linalg.norm(h1.position - h2.position)
                # 聚合条件：距离足够近，且电荷异性相吸（简化为电荷符号不同）
                # 或者两者都是中性粒子，且距离极近
                if dist < self.grid.voxel_size * 0.8: # 聚合半径略小于捕获半径
                    if (h1.charge * h2.charge < 0) or (h1.charge == 0 and h2.charge == 0 and dist < self.grid.voxel_size * 0.2):
                        h1.aggregate(h2)
                        # 如果 h2 捕获了诺亚元，转移给 h1
                        if h2.captured_noema:
                            h1.captured_noema = h2.captured_noema
                            h2.captured_noema = None # 清空被聚合粒子的诺亚元
                        break # h1 聚合了一个粒子，继续检查下一个 h1