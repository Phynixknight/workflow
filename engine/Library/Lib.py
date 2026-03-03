# -*- coding: utf-8 -*-
# @Time    : 2021/1/28 下午4:55
# @Author  : gaishi
# @Site    : 
# @File    : Lib.py
# @Software: IntelliJ IDEA
import inspect


class Lib:  # 用统一的方式调用Lib中的functions
    lib_ops = {'double': {}, 'single': {}}  # double: 输入两个profile, single: 输入一个profile

    @classmethod
    def get(cls, op_name, mode='single'):
        return cls.lib_ops[mode][op_name]

    @staticmethod
    def modification(lib_op, lib_type):
        if lib_type == 'value':
            return lambda profile, field, profile2=None, field2=None, **kwargs: lib_op(profile.get(field, ""), **kwargs)
        elif lib_type == 'value_double':
            return lambda profile, field, profile2=None, field2=None, **kwargs: lib_op(profile.get(field, ""),
                                                                                       profile2.get(field2, ""),
                                                                                       **kwargs)
        elif lib_type == 'profile_double':
            return lib_op
        elif lib_type == 'profile':
            return lambda profile, field, profile2=None, field2=None, **kwargs: lib_op(profile, field, **kwargs)
        return lib_op

    @classmethod
    def register(cls, function_dic):  # 注册library函数, 后续改为可根据library函数入参自动选择lib_type
        for func_name in function_dic:
            op_func = function_dic[func_name]
            if not inspect.isfunction(op_func):
                continue
            if func_name[:8] == 'learner_':
                op_name = func_name[8:]
                if op_name in {'similarity_string', 'match_mayson', 'time_scope_cache', 'match_entity_time',
                               'time_equal', 'datetime_delta', 'match_by_body_feature'}:
                    cls.lib_ops['double'][op_name] = cls.modification(op_func, 'profile_double')
                elif op_name in {'get_keys'}:
                    cls.lib_ops['single'][op_name] = cls.modification(op_func, 'profile')
                else:
                    cls.lib_ops['single'][op_name] = cls.modification(op_func, 'value')
                    cls.lib_ops['double'][op_name] = cls.modification(op_func, 'value_double')

    @classmethod
    def need_copy(cls, op_name):
        # 某些op会修改profile中的信息，在操作前进行复制，避免影响其他layer
        if op_name in {'similarity_string'}:
            return True
        return False

    @staticmethod
    def get_from_cache(dic, key, func):
        # 从缓存结构中取数据
        if key not in dic:
            dic[key] = func()
        return dic[key]
