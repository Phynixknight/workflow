# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : Scheduler.py
# @Software: PyCharm

from collections import deque


class Scheduler:
    """Layer图调度器"""
    def __init__(self, engine):
        """
        :param engine: 引擎实例
        """
        self.engine = engine
        self.layers = engine.layers
        self.layer_map = {layer.id: layer for layer in self.layers}
        self.visited = set()
        self.execution_order = []

    def topologically_sort(self):
        """对Layer图进行拓扑排序，确定执行顺序"""
        # 计算每个节点的入度
        in_degree = {layer.id: 0 for layer in self.layers}
        for layer in self.layers:
            # 处理所有类型的依赖
            all_pre_layers = []
            for pre_layer in layer.layers_pre_data:
                all_pre_layers.append(pre_layer)
            for pre_layer in layer.layers_pre_active:
                if isinstance(pre_layer, list):
                    all_pre_layers.extend(pre_layer)
                else:
                    all_pre_layers.append(pre_layer)
            for pre_layer in layer.layers_pre_inactive:
                all_pre_layers.append(pre_layer)
            
            # 去重，避免重复计算入度
            unique_pre_layers = []
            seen = set()
            for pre_layer in all_pre_layers:
                if pre_layer.id not in seen:
                    seen.add(pre_layer.id)
                    unique_pre_layers.append(pre_layer)
            
            # 计算入度
            for pre_layer in unique_pre_layers:
                if pre_layer.id in in_degree:
                    in_degree[pre_layer.id] += 1

        # 使用队列进行拓扑排序
        queue = deque([layer for layer in self.layers if in_degree[layer.id] == 0])
        self.execution_order = []

        while queue:
            layer = queue.popleft()
            self.execution_order.append(layer)
            
            # 更新后继节点的入度
            for post_layer in layer.layers_post_data:
                if post_layer.id in in_degree:
                    in_degree[post_layer.id] -= 1
                    if in_degree[post_layer.id] == 0:
                        queue.append(post_layer)

        # 如果没有找到入度为0的节点，尝试使用所有节点
        if not self.execution_order:
            self.execution_order = self.layers
        # 检查是否所有节点都被处理
        elif len(self.execution_order) != len(self.layers):
            # 尝试添加未处理的节点
            for layer in self.layers:
                if layer not in self.execution_order:
                    self.execution_order.append(layer)

        return self.execution_order

    def schedule(self):
        """调度Layer图的执行"""
        # 进行拓扑排序，确定执行顺序
        execution_order = self.topologically_sort()
        
        # 执行每个Layer
        for layer in execution_order:
            layer.execute()
            
            # 记录执行结果
            layer.execute_clues()

    def get_execution_order(self):
        """获取执行顺序"""
        if not self.execution_order:
            self.topologically_sort()
        return self.execution_order

    def visualize_execution(self):
        """可视化执行顺序"""
        execution_order = self.get_execution_order()
        print("Execution Order:")
        for i, layer in enumerate(execution_order):
            print(f"{i+1}. {layer.name_layer} ({layer.name_class})")
            print(f"   Dependencies: {[l.name_layer for l in layer.layers_pre_data]}")
            print(f"   Active Dependencies: {[l.name_layer for l in layer.layers_pre_active]}")
            print(f"   Inactive Dependencies: {[l.name_layer for l in layer.layers_pre_inactive]}")
            print()
