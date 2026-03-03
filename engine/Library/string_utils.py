# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : string_utils.py
# @Software: PyCharm


def learner_string_lower(content):
    return content.lower() if type(content) == str else ''


def learner_string_upper(content):
    return content.upper() if type(content) == str else ''


def learner_in(y, stx):
    return y in stx


def learner_not_in(y, stx):
    return False if y in stx else True


def learner_include(x, y):
    return y in x


def learner_bi_include(x, y):
    return x in y or y in x


def learner_bi_issubset(x, y):
    return set(x).issubset(set(y)) or set(y).issubset(set(x))


def learner_intersection(x, y):
    return True if set(x) & set(y) else False


def learner_eq(y, stx):
    return False if sum_all([1 if x != y else 0 for x in stx]) else True


def learner_non_eq(y, stx):
    return True if sum_all([1 if x != y else 0 for x in stx]) else True


def learner_str_like(y, stx):
    return False if sum_all([1 if x in y or y in x else 0 for x in stx]) else True


def learner_str_not_like(y, stx):
    return True if not sum_all([1 if x in y or y in x else 0 for x in stx]) else False


def learner_join(list_ob, join_tip=';'):
    """将列表的内容进行拼接"""
    if list_ob:
        return join_tip.join([v for v in list_ob if v.strip() and type(v) == str])
    return ''


def sum_all(iters, typee='list'):
    if len(iters) == 0:
        if typee == 'set':
            return set()
        return []
    type_iter = type(iters[0])
    x = iters[0]
    if type_iter == list or type_iter == dict or type_iter == set:
        x = iters[0].copy()
    if type_iter == set:
        for it in iters[1:]:
            x = x | it
    else:
        for it in iters[1:]:
            x += it
    return x
