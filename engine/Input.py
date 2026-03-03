# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Input.py
# @Software: IntelliJ IDEA

from .Layer import Layer


class Input(Layer):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre or [], type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self, data):
        pass


class Input_Profile(Input):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self, profiles):
        self.data = profiles


class Input_Record(Input):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self, record):
        self.data = record


class Input_Mayson(Input):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self, mayson):
        self.data = mayson


class Input_DRG(Input):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self, drg_record):
        self.data = drg_record


class Input_Recognize(Input):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self, recorgnize):
        self.data = recorgnize


class Input_Value(Input):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self, value):
        self.data = value


class Input_Makeup(Input):
    def __init__(self, name, layers_pre=None, type_learner='none', type_activator=None, type_loss='none', args_activator=None, args_learner=None):
        super().__init__(name, layers_pre, type_learner, type_activator, type_loss, args_activator, args_learner)

    def init_data(self):
        self.data = []
