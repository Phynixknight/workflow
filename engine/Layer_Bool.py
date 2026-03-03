# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Layer_Bool.py
# @Software: IntelliJ IDEA

from .Layer import Layer


class Layer_Bool(Layer):
    def __init__(self, name, layers_pre, type_learner, type_activator=None, type_loss=None, args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)
    
    def execute(self):
        """执行布尔逻辑"""
        # 根据前置依赖来判断是否执行
        no_need_execute = False
        # 0 或空 需要执行
        no_need_execute_active = sum([0 if layer.is_active else 1 for layer in self.layers_pre_active])
        no_need_execute_inactive = sum([1 if layer.is_active else 0 for layer in self.layers_pre_inactive])
        if no_need_execute_active or no_need_execute_inactive:
            no_need_execute = True

        if no_need_execute:
            return
        
        # 执行布尔逻辑
        bool_exp = self.args_learner.get('bool_exp', 'and')
        if bool_exp == 'and':
            self.is_active = all(layer.is_active for layer in self.layers_pre_data)
        elif bool_exp == 'or':
            self.is_active = any(layer.is_active for layer in self.layers_pre_data)
        elif bool_exp == 'not':
            if len(self.layers_pre_data) == 1:
                self.is_active = not self.layers_pre_data[0].is_active
        
        # 如果激活，添加数据
        if self.is_active:
            self.data = [{'bool_result': True}]


class Layer_Bool_And(Layer_Bool):
    def __init__(self, name, layers_pre, type_learner='none', type_activator=None, type_loss=None, args_activator=None, args_learner=None):
        # 设置默认的布尔表达式为 'and'
        if args_learner is None:
            args_learner = {}
        args_learner.setdefault('bool_exp', 'and')
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)


class Layer_Bool_Or(Layer_Bool):
    def __init__(self, name, layers_pre, type_learner='none', type_activator=None, type_loss=None, args_activator=None, args_learner=None):
        # 设置默认的布尔表达式为 'or'
        if args_learner is None:
            args_learner = {}
        args_learner.setdefault('bool_exp', 'or')
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)


class Layer_Bool_Not(Layer_Bool):
    def __init__(self, name, layers_pre, type_learner='none', type_activator=None, type_loss=None, args_activator=None, args_learner=None):
        # 设置默认的布尔表达式为 'not'
        if args_learner is None:
            args_learner = {}
        args_learner.setdefault('bool_exp', 'not')
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)
