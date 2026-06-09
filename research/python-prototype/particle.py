import numpy as np
from abc import ABC, abstractmethod

class Particle(ABC):
    """
    Layer 1: 物质层基础粒子
    """
    def __init__(self, position: np.ndarray, velocity: np.ndarray):
        self.position = position.astype(np.float32)
        self.velocity = velocity.astype(np.float32)
        self.is_active = True

    @abstractmethod
    def update(self, dt: float, grid: 'WorldGrid'):
        pass

class HadronSand(Particle):
    """
    强子沙 (Hadron Sand): 质量与电荷的载体。
    """
    ELEMENT_MAP = {
        1: "Hydrogen",
        6: "Carbon",
        26: "Iron"
    }

    def __init__(self, position: np.ndarray, velocity: np.ndarray, protons: int, electrons: int):
        super().__init__(position, velocity)
        self.protons = protons
        self.electrons = electrons
        # 质量简化为质子数
        self.mass = float(protons)
        # 电荷
        self.charge = float(protons - electrons)
        # 聚合能级 (简化为初始值，实际应动态计算)
        self.binding_energy = 0.0 # eV
        # 捕获的诺亚元
        self.captured_noema: 'NoemaPrime' = None
        # 聚合状态
        self.is_aggregated = False

    def get_element_type(self) -> str:
        return self.ELEMENT_MAP.get(self.protons, "Unknown")

    def aggregate(self, other_hadron: 'HadronSand'):
        """
        将另一个强子沙聚合到当前强子沙。
        简化版：直接合并质子和电子。
        """
        self.protons += other_hadron.protons
        self.electrons += other_hadron.electrons
        self.mass = float(self.protons)
        self.charge = float(self.protons - self.electrons)
        other_hadron.is_active = False # 被聚合的粒子失活
        other_hadron.is_aggregated = True
        # 简化版：聚合后结合能增加
        self.binding_energy += other_hadron.binding_energy + 1.0 # 假设每次聚合增加1.0eV

    def update(self, dt: float, grid: 'WorldGrid'):
        # 1. 广播质量到网格 (Layer 0 交互)
        grid.update_curvature(self.position, self.mass)
        
        # 2. 根据曲率更新速度 (测地线运动简化版)
        # 这里的逻辑是：加速度 = -梯度(曲率)
        grad_curvature = grid.get_gradient('curvature', self.position)
        acceleration = grad_curvature * 1.0 # 耦合常数
        
        self.velocity += acceleration * dt
        self.position += self.velocity * dt

class LeptonFlow(Particle):
    """
    轻子流 (Lepton Flow): 能量的血液。
    """
    def __init__(self, position: np.ndarray, velocity: np.ndarray, energy: float):
        super().__init__(position, velocity)
        self.energy = energy

    def update(self, dt: float, grid: 'WorldGrid'):
        # 轻子流主要受电磁场和热场影响，MVP 阶段暂只做直线运动
        self.position += self.velocity * dt
        # 撞击强子沙的逻辑将在 Engine 中处理

class NoemaPrime(Particle):
    """
    诺亚元 (Noema Prime): 携带信息的种子。
    连接物理层与起源层的桥梁。
    """
    def __init__(self, position: np.ndarray, velocity: np.ndarray, pattern_hash: str):
        super().__init__(position, velocity)
        self.pattern_hash = pattern_hash
        self.is_captured = False

    def update(self, dt: float, grid: 'WorldGrid'):
        if not self.is_captured:
            # 诺亚元在场中漂流，受微弱引力影响
            grad_curvature = grid.get_gradient('curvature', self.position)
            self.velocity += grad_curvature * 0.1 * dt
            self.position += self.velocity * dt
