# -*- coding: utf-8 -*-
# @Time    : 2022/12/27 17:58
# @Author  : wangjianguang
# @Site    : 
# @File    : utils.py
# @Software: PyCharm
import re


class EngineDB:
    @staticmethod
    def update_rule_config(rule_id, layer_struct, use_customer_db=False):
        # todo() 若模板的节点结构发生变化，何时刷新查因图?
        pass

    @staticmethod
    def load_rule_config(rule_id, db=None):
        # 载入规则查因图
        pass

    @classmethod
    def select_fly_show_rules(cls, _sorted=False):
        pass

    @classmethod
    def get_rule_create_time(cls):
        pass

    @staticmethod
    def update_fly_show_rules(item_list):
        # 更新规则列表
        pass

    @staticmethod
    def gen_new_rule_id(rule_type='EH'):
        # 生成新规则id
        pass

    @staticmethod
    def sort_key(rule_id):
        _id = re.findall(r'\d+', rule_id)
        _v = re.search(r'^[A-Za-z]+', rule_id).group().upper()
        if _v == 'E':
            _v = 'EC'
        return f"{_v}_{int(_id[0]) % 10000:07d}_{'_'.join(_id[1:])}_{int(_id[0]) // 10000}"
