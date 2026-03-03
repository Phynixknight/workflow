# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : math_utils.py
# @Software: PyCharm


# 二元标量谓词运算——大于
learner_max = lambda x, y: True if x > y else False
# 二元标量谓词运算——小于
learner_min = lambda x, y: True if x < y else False
# 一元标量谓词运算——第一个总为好
learner_first = lambda x, y: False
# 一元标量谓词运算——第一个总为好
learner_last = lambda x, y: True
# 二元标量谓词运算——比较大小，A>B True ，则 B>A 默认就是False
learner_larger = lambda x, y: x > y
learner_larger_equal = lambda x, y: x >= y

learner_less = lambda x, y: x < y
learner_equal_less = lambda x, y: x <= y
learner_equal = lambda x, y: x == y

learner_difference = lambda x, y: x - y


def learner_equal_float(x, y, escape=0.0001):
    """两个数值是否相等，escape忽略的最小误差"""
    x = learner_to_float(x)
    y = learner_to_float(y)
    if x is None or y is None:
        return False
    return abs(x - y) < escape


def learner_larger_equal_float(x, y, escape=0.0001):
    x = learner_to_float(x)
    y = learner_to_float(y)
    if x is None or y is None:
        return False
    return x - y > -escape


def learner_value_scope(content, floor=None, top=None, default=True):
    """返回位于范围区间内的数据"""
    _content = None
    if floor is not None:
        _content = _check_value_type(content, floor)
        if _content is None:
            return default
        if _content < floor:
            return False
    if top is not None:
        if _content is None:
            _content = _check_value_type(content, top)
        if _content is None:
            return default
        if _content > top:
            return False
    return default


def _check_value_type(content, target_value):
    if type(content) == type(target_value):
        return content
    elif isinstance(content, str):
        if isinstance(target_value, int):
            if content.isdigit():
                return int(content)
            elif re.search(r'^[+-]?\d+\.\d*$', content):
                return float(content)
            else:
                return None
        elif isinstance(target_value, float):
            if re.search(r'^[+-]?\d+\.?\d*$', content):
                return float(content)
            else:
                return None
    return type(target_value)(content)


def learner_to_float(content):
    if isinstance(content, str):
        if re.match(r'\d+\.?\d*\Z', content):
            return float(content)
    elif isinstance(content, float):
        return content
    elif isinstance(content, int):
        return content
    return None


learner_to_string = lambda obj: str(obj)


# 从regex_utils模块导入re模块
import re
