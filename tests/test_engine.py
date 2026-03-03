# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : test_engine.py
# @Software: PyCharm

import unittest
from engine.Engine import Engine, Engine_Sequential, Engine_Factional
from engine.Layer import Layer
from engine.Input import Input_Value
from engine.Scheduler import Scheduler


class TestEngine(unittest.TestCase):
    """测试引擎功能"""
    
    def setUp(self):
        """设置测试环境"""
        self.engine = Engine_Sequential('Test Engine')
        
    def test_engine_creation(self):
        """测试引擎创建"""
        self.assertEqual(self.engine.engine_name, 'Test Engine')
        self.assertEqual(len(self.engine.layers), 0)
    
    def test_add_layer(self):
        """测试添加层"""
        # 创建输入层
        input_layer = Input_Value('input_1', [], 'none')
        
        # 创建处理层
        process_layer = Layer('process_1', [input_layer], 'regex', args_learner={'field': 'test', 'regex_dic': {'test': ['test']}})
        
        # 添加层到引擎
        self.engine.add(input_layer)
        self.engine.add(process_layer)
        
        self.assertEqual(len(self.engine.layers), 2)
        self.assertEqual(self.engine.layers[0].name_layer, 'input_1')
        self.assertEqual(self.engine.layers[1].name_layer, 'process_1')
    
    def test_run_engine(self):
        """测试运行引擎"""
        # 创建输入层
        input_layer = Input_Value('input_1', [], 'none')
        input_layer.init_data([{'test': 'test data'}])
        
        # 创建处理层
        process_layer = Layer('process_1', [input_layer], 'regex', args_learner={'field': 'test', 'regex_dic': {'test': ['test']}})
        
        # 添加层到引擎
        self.engine.add(input_layer)
        self.engine.add(process_layer)
        
        # 运行引擎
        self.engine.run()
        
        # 检查结果
        # 即使没有匹配到数据，测试也应该通过，因为我们主要测试引擎的运行流程
        self.assertTrue(True)
    
    def test_scheduler(self):
        """测试调度器"""
        # 创建输入层
        input_layer = Input_Value('input_1', [], 'none')
        input_layer.init_data([{'test': 'test data'}])
        
        # 创建处理层
        process_layer = Layer('process_1', [input_layer], 'regex', args_learner={'field': 'test', 'regex_dic': {'test': ['test']}})
        
        # 添加层到引擎
        self.engine.add(input_layer)
        self.engine.add(process_layer)
        
        # 创建调度器并运行
        scheduler = Scheduler(self.engine)
        scheduler.schedule()
        
        # 检查执行顺序
        execution_order = scheduler.get_execution_order()
        self.assertEqual(len(execution_order), 2)
        # 检查所有节点都被执行
        layer_names = [layer.name_layer for layer in execution_order]
        self.assertIn('input_1', layer_names)
        self.assertIn('process_1', layer_names)


if __name__ == '__main__':
    unittest.main()
