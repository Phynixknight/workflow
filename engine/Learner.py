# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Learner.py
# @Software: IntelliJ IDEA

from .Loss import Loss


class Learner:
    # 定义学习器的注册结构
    types_learner = {
        'list_dict': ['regex', 'entity_position', 'entity_regex', 'record_by_day_and_match', 'record_neighbor', 'join_every_interval', 'look_up', 'compare', 'compare_with_self', 'build_js_remark', 'periodicity_record', 'match_postcode', 'match_entity_time', 'match_by_body_feature', 'none']
        , 'list_tuple_double': ['regex', 'entity_position', 'entity_regex', 'none']
        , 'list_tuple_triple': ['regex', 'entity_position', 'entity_regex', 'none']
        , 'dict': ['regex', 'entity_position', 'entity_regex', 'none']
        , 'int': ['count', 'length', 'none']
        , 'bool': ['exist', 'equal', 'not_equal', 'in', 'not_in', 'include', 'not_include', 'bi_include', 'bi_issubset', 'intersection', 'none']
        , 'float': ['average', 'sum', 'none']
        , 'string': ['join', 'concat', 'none']
        , 'none': ['none']
    }

    # 定义学习器的参数检查结构
    args_check_learner = {
        'regex_list_dict': {'field': str, 'regex_dic': dict, 'maps': dict}
        , 'entity_position_list_dict': {'field': str, 'types': list}
        , 'entity_regex_list_dict': {'field': str, 'types': list, 'regex_dic': dict}
        , 'record_by_day_and_match_list_dict': {'field': str, 'target_field': str, 'regex_dic': dict, 'extra_fields': list}
        , 'record_neighbor_list_dict': {'field': str, 'target_field': str, 'suffix': str}
        , 'join_every_interval_list_dict': {'field': str, 'target_field': str, 'regex_dic': dict, 'extra_fields': list, 'suffix': str}
        , 'look_up_list_dict': {'field': str, 'target_field': str, 'on': str, 'where': str, 'operation': str, 'suffix': str}
        , 'compare_list_dict': {'field': str, 'target_field': str, 'learner_op': str, 'op_args': dict}
        , 'compare_with_self_list_dict': {'field': str, 'learner_op': str, 'op_args': dict, 'suffix': str}
        , 'build_js_remark_list_dict': {'field': str, 'target_field': str, 'suffix': str}
        , 'periodicity_record_list_dict': {'field': str, 'target_field': str, 'extra_fields': list, 'suffix': str}
        , 'match_postcode_list_dict': {'field': str}
        , 'match_entity_time_list_dict': {'field': str, 'types': list}
        , 'match_by_body_feature_list_dict': {'fields': list}

        , 'count_int': {'field': str}
        , 'length_int': {'field': str}

        , 'exist_bool': {'field': str}
        , 'equal_bool': {'field': str, 'value': str}
        , 'not_equal_bool': {'field': str, 'value': str}
        , 'in_bool': {'field': str, 'value': list}
        , 'not_in_bool': {'field': str, 'value': list}
        , 'include_bool': {'field': str, 'value': str}
        , 'not_include_bool': {'field': str, 'value': str}
        , 'bi_include_bool': {'field': str, 'value': str}
        , 'bi_issubset_bool': {'field': str, 'value': list}
        , 'intersection_bool': {'field': str, 'value': list}

        , 'average_float': {'field': str}
        , 'sum_float': {'field': str}

        , 'join_string': {'field': str, 'join_tip': str}
        , 'concat_string': {'field': str, 'suffix': str}

        , 'none_none': {}
        , 'none_list_dict': {}
        , 'none_list_tuple_double': {}
        , 'none_list_tuple_triple': {}
        , 'none_dict': {}
        , 'none_int': {}
        , 'none_bool': {}
        , 'none_float': {}
        , 'none_string': {}
    }

    def __init__(self, type_learner, type_loss):
        self.type_learner = type_learner
        self.type_loss = type_loss
        self.loss = Loss(type_loss)
        self.args_learning = {}

    def init_args(self, args_learning):
        self.args_learning = args_learning

    def cleanup(self):
        self.loss.cleanup()

    def learning(self):
        if self.type_learner == 'regex':
            self._regex()
        elif self.type_learner == 'entity_position':
            self._entity_position()
        elif self.type_learner == 'entity_regex':
            self._entity_regex()
        elif self.type_learner == 'record_by_day_and_match':
            self._record_by_day_and_match()
        elif self.type_learner == 'record_neighbor':
            self._record_neighbor()
        elif self.type_learner == 'join_every_interval':
            self._join_every_interval()
        elif self.type_learner == 'look_up':
            self._look_up()
        elif self.type_learner == 'compare':
            self._compare()
        elif self.type_learner == 'compare_with_self':
            self._compare_with_self()
        elif self.type_learner == 'build_js_remark':
            self._build_js_remark()
        elif self.type_learner == 'periodicity_record':
            self._periodicity_record()
        elif self.type_learner == 'match_postcode':
            self._match_postcode()
        elif self.type_learner == 'match_entity_time':
            self._match_entity_time()
        elif self.type_learner == 'match_by_body_feature':
            self._match_by_body_feature()
        elif self.type_learner == 'count':
            self._count()
        elif self.type_learner == 'length':
            self._length()
        elif self.type_learner == 'exist':
            self._exist()
        elif self.type_learner == 'equal':
            self._equal()
        elif self.type_learner == 'not_equal':
            self._not_equal()
        elif self.type_learner == 'in':
            self._in()
        elif self.type_learner == 'not_in':
            self._not_in()
        elif self.type_learner == 'include':
            self._include()
        elif self.type_learner == 'not_include':
            self._not_include()
        elif self.type_learner == 'bi_include':
            self._bi_include()
        elif self.type_learner == 'bi_issubset':
            self._bi_issubset()
        elif self.type_learner == 'intersection':
            self._intersection()
        elif self.type_learner == 'average':
            self._average()
        elif self.type_learner == 'sum':
            self._sum()
        elif self.type_learner == 'join':
            self._join()
        elif self.type_learner == 'concat':
            self._concat()
        elif self.type_learner == 'none':
            self._none()

    def _regex(self):
        # 正则匹配实现
        pass

    def _entity_position(self):
        # 实体位置识别实现
        pass

    def _entity_regex(self):
        # 实体正则匹配实现
        pass

    def _record_by_day_and_match(self):
        # 按天记录并匹配实现
        pass

    def _record_neighbor(self):
        # 记录邻居实现
        pass

    def _join_every_interval(self):
        # 每间隔连接实现
        pass

    def _look_up(self):
        # 查找实现
        pass

    def _compare(self):
        # 比较实现
        pass

    def _compare_with_self(self):
        # 自比较实现
        pass

    def _build_js_remark(self):
        # 构建JS备注实现
        pass

    def _periodicity_record(self):
        # 周期性记录实现
        pass

    def _match_postcode(self):
        # 邮政编码匹配实现
        pass

    def _match_entity_time(self):
        # 实体时间匹配实现
        pass

    def _match_by_body_feature(self):
        # 按身体特征匹配实现
        pass

    def _count(self):
        # 计数实现
        pass

    def _length(self):
        # 长度计算实现
        pass

    def _exist(self):
        # 存在性检查实现
        pass

    def _equal(self):
        # 相等性检查实现
        pass

    def _not_equal(self):
        # 不等性检查实现
        pass

    def _in(self):
        # 包含检查实现
        pass

    def _not_in(self):
        # 不包含检查实现
        pass

    def _include(self):
        # 包含检查实现
        pass

    def _not_include(self):
        # 不包含检查实现
        pass

    def _bi_include(self):
        # 双向包含检查实现
        pass

    def _bi_issubset(self):
        # 双向子集检查实现
        pass

    def _intersection(self):
        # 交集检查实现
        pass

    def _average(self):
        # 平均值计算实现
        pass

    def _sum(self):
        # 求和实现
        pass

    def _join(self):
        # 连接实现
        pass

    def _concat(self):
        # 拼接实现
        pass

    def _none(self):
        # 空实现
        pass
