# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Loss.py
# @Software: IntelliJ IDEA


class Loss:
    def __init__(self, type_loss):
        self.type_loss = type_loss
        self.info = []

    def cleanup(self):
        self.info = []

    def set_info(self, info):
        self.info = info
