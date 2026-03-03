# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Layer_Calculate.py
# @Software: IntelliJ IDEA

from .Layer import Layer


class Layer_Calculate(Layer):
    def __init__(self, name, layers_pre, type_learner='none', type_activator=None, type_loss=None, args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)
