# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Layer_Biz_CQC.py
# @Software: IntelliJ IDEA

from .Layer import Layer


class Layer_Biz_CQC(Layer):
    def __init__(self, name, layers_pre, type_learner='none', type_activator=None, type_loss=None, args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def get_biz_cqc_result(self):
        # 返回质控结果
        pass
