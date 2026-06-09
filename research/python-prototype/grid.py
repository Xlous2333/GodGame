import numpy as np
from typing import Tuple

class WorldGrid:
    """
    Layer 0: 以太层 (场模拟) - 空间网格场
    负责存储和计算 Voxel 网格中的场密度叠加态。
    """
    def __init__(self, shape: Tuple[int, int, int], voxel_size: float = 1.0):
        self.shape = shape
        self.voxel_size = voxel_size
        
        # Curvature (引力场曲率)
        self.curvature = np.zeros(shape, dtype=np.float32)
        
        # Luminance (亮度/电磁场)
        self.luminance = np.zeros(shape, dtype=np.float32)
        
        # Thermal Energy (热能密度)
        self.thermal_energy = np.zeros(shape, dtype=np.float32)
        
        # Momentum Vector Flow (动量场 - 3通道存储向量)
        self.momentum_flow = np.zeros((*shape, 3), dtype=np.float32)

    def clear_fields(self):
        """每一帧开始前清空场叠加态"""
        self.curvature.fill(0)
        self.luminance.fill(0)
        self.thermal_energy.fill(0)
        self.momentum_flow.fill(0)

    def get_voxel_index(self, position: np.ndarray) -> Tuple[int, int, int]:
        """将世界坐标转换为网格索引"""
        idx = (position / self.voxel_size).astype(int)
        return tuple(np.clip(idx, 0, np.array(self.shape) - 1))

    def update_curvature(self, pos: np.ndarray, mass: float):
        """
        更新网格的曲率场。
        公式: Grid.Curvature = Σ (Hadron.Mass / distance^2)
        MVP 简化版：计算单个质量源对网格中所有点的影响。
        在大规模模拟中，这将由 GPU 或局部计算优化。
        """
        # 遍历网格中的每个体素
        for x in range(self.shape):
            for y in range(self.shape):
                for z in range(self.shape):
                    grid_pos = np.array([x, y, z]) * self.voxel_size
                    dist_sq = np.sum((grid_pos - pos)**2)
                    
                    # 软化因子防止除零，并避免近距离引力过强
                    if dist_sq < self.voxel_size**2:
                        dist_sq = self.voxel_size**2 
                    
                    self.curvature[x, y, z] += mass / dist_sq

    def get_curvature_at(self, pos: np.ndarray) -> float:
        idx = self.get_voxel_index(pos)
        return self.curvature[idx]

    def get_field_at(self, field_type: str, pos: np.ndarray) -> np.ndarray:
        """
        获取指定场在某位置的值。
        Args:
            field_type: 场的类型，如 'curvature', 'luminance', 'thermal_energy', 'momentum_flow'
            pos: 世界坐标
        Returns:
            场的值 (float 或 np.ndarray)
        """
        idx = self.get_voxel_index(pos)
        field = getattr(self, field_type)
        return field[idx]

    def get_gradient(self, field_type: str, pos: np.ndarray) -> np.ndarray:
        """
        获取指定场在某位置的梯度向量 (用于测地线更新)。
        简化版：数值梯度。
        """
        idx = np.array(self.get_voxel_index(pos))
        field = getattr(self, field_type)
        
        grad = np.zeros(3)
        for i in range(3):
            next_idx = idx.copy()
            prev_idx = idx.copy()
            
            # 边界检查
            if idx[i] + 1 < self.shape[i]: 
                next_idx[i] += 1
            else: # 如果在边界，则使用当前点的值
                next_idx[i] = idx[i]

            if idx[i] - 1 >= 0: 
                prev_idx[i] -= 1
            else: # 如果在边界，则使用当前点的值
                prev_idx[i] = idx[i]
            
            # 计算中心差分
            grad[i] = (field[tuple(next_idx)] - field[tuple(prev_idx)]) / (2 * self.voxel_size)
        return grad