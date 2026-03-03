# -*- coding: utf-8 -*-
# @Time    : 2021/1/12 下午4:16
# @Author  : gaishi
# @Site    : 
# @File    : Layer.py
# @Software: IntelliJ IDEA

import re
from .Activity import Activity
from .Learner import Learner


_type_re = type(re.compile(''))


class LayerBase:
    """Layer基类，定义所有Layer的共同接口"""
    # 获得学习器和激活器注册的方法和参数
    types_activator, args_check_activator, _ = Activity.register()
    dic_args_types = {
        'types': '【必】栏目位置'
        , 'rids': '文书位置'
        , 'aids': '字段位置'
        , 'tids': '栏目类型'
        , 'exist': '存在状态'
        , 'field': '【必】作用域字段'
        , 'fields': '【必】作用域列表'
        , 'regex_dic': '【必】匹配词典'
        , 'new_filed': '【选】新字段名'
        , 'suffix': '【选】新名后缀'
        , 'learner_op': '【必】学习器子操作'
        , 'op_args': '子操作参数'
        , 'expression': '【必】飞天表达式'
        , 'cqc_items': '【必】质控项配置'
        , 'cqc_ids': '【必】质控三级项'
        , 'condition_defect': '【必】缺陷条件'
        , 'condition_dissatisfy': '【必】不满足条件'
        , 'on': '【必】SQL on [默]in'
        , 'where': '【选】SQL where'
        , 'operation': '【必】SQL join [默]right_join'
        , 'typee': '【必】field 类型 [默]str'
        , 'maps': '【选】同义扩展词典'
        , 'cqc': '【选】'
        , 'entities': '【选】质控业务展示实体'
        , 'condition_entity': '【选】实体生效条件'
    }

    def __init__(self, name, layers_pre, type_learner, type_activator=None, type_loss=None, args_activator=None, args_learner=None):
        """
        :param name: 结点名称
        :param layers_pre: 结点前置依赖结点
        :param type_learner: 学习器类型
        :param type_activator: 激活器类型
        :param type_loss: 损失函数类型
        :param args_activator: 激活器参数
        :param args_learner: 学习器参数
        """
        # step1：信息初始化
        # 初始化：id
        self.id = 0
        # 初始化：静态信息
        self.name_class = self.__class__.__name__
        self.name_layer = name
        self.type_learner = type_learner
        self.type_activator = 'satisfy' if type_activator is None else type_activator
        self.type_loss = 'list_dict' if type_loss is None or type_loss in {'list_tuple_triple', 'list_tuple_double'} else type_loss
        self.args_learner = {} if args_learner is None else args_learner
        self.args_activator = dict(active_scope='any', active_op='satisfy') if args_activator is None else args_activator
        # 初始化：输出信息初始化
        self.data = []
        self.is_active = False

        # 前置数据依赖结点、前置激活状态依赖结点、前置非激活状态依赖结点
        if len(layers_pre) <= 1 or type(layers_pre[0]) != list:
            layers_pre = [layers_pre, layers_pre, []]
        self.layers_post_data = []
        self.layers_pre_data = layers_pre[0].copy()
        self.layers_pre_active = layers_pre[1].copy()
        self.layers_pre_inactive = layers_pre[2].copy()
        self.layers_pre = [self.layers_pre_data, self.layers_pre_active, self.layers_pre_inactive]

        # step2：参数检查
        assert type(layers_pre) == list
        for layers_pre_dependency in layers_pre:
            assert type(layers_pre_dependency) == list
        self._check_args(self.type_loss, self.type_learner, self.args_learner,
                         Learner.args_check_learner, Learner.types_learner)
        self._check_args(self.type_loss, self.type_activator, self.args_activator, self.args_check_activator, self.types_activator)

        # step3：内部对象初始化
        # 定义学习器、激活器
        self.learner = Learner(self.type_learner, self.type_loss)
        self.activator = None
        # 初始化激活器
        self._interpreter_activator(self.type_loss, self.type_activator, self.args_activator)
        # 初始化学习器
        self._interpreter_learner(self.args_learner)

        # step4：飞天引擎，追踪结果
        self._layer_execute_result = {
            'data_learner': 'None'
            , 'result_loss': 'None'
            , 'result_activator': 'None'
            , 'result_activator_no': 'None'
            , 'activator_status': 'None'
            , 'executor_status': 'None'
        }
        self._post_layers()

        self.show_columns = self._get_show_columns()
        self.show_columns_forward = self._get_show_columns_forward()

        self.show_debug = False
        self.show_debug_pre = False
        self.layer_debug_info = self._gen_debug_info()

    def cleanup(self):
        """清理Layer状态"""
        self.is_active = False
        self.data.clear()
        self.learner.cleanup()
        self.activator.cleanup()
        self._layer_execute_result['data_learner'] = 'None'
        self._layer_execute_result['result_loss'] = 'None'
        self._layer_execute_result['result_activator'] = 'None'
        self._layer_execute_result['result_activator_no'] = 'None'
        self._layer_execute_result['activator_status'] = 'None'
        self._layer_execute_result['executor_status'] = 0

    def execute(self):
        """执行Layer逻辑"""
        # 根据前置依赖来判断是否执行
        no_need_execute = False
        # 0 或空 需要执行
        no_need_execute_active = sum([0 if layer.is_active else 1 for layer in self.layers_pre_active])
        no_need_execute_inactive = sum([1 if layer.is_active else 0 for layer in self.layers_pre_inactive])
        if no_need_execute_active or no_need_execute_inactive:
            no_need_execute = True

        if no_need_execute:
            return
        self.learner.learning()
        # 初始化激活数据
        self.activator.init(self.learner.loss)
        # 进行激活操作
        self.activator.active()
        # 检验激活函数的激活状态，并对Layer的激活状态和信息传递进行改变
        self._is_activate()
        return

    # 取配置信息，以保存到文件中
    def get_layer_struct(self):
        inputs = [int(layer.id[4:]) for layer in self.layers_pre_data]
        if len(self.layers_pre_active) > 0 and type(self.layers_pre_active[0]) == list:
            pre_active = [[int(layer.id[4:]) for layer in layers] for layers in self.layers_pre_active]
        else:
            pre_active = [int(layer.id[4:]) for layer in self.layers_pre_active]
        return {
            'node_type': self.name_class
            , 'node_name': self.name_layer
            , 'inputs': inputs
            , 'outputs': [int(v.id[4:]) for v in self.layers_post_data]
            , 'dependencies': [inputs, pre_active, [int(layer.id[4:]) for layer in self.layers_pre_inactive]]
            , 'loss_type': self.type_loss
            , 'activator_type': self.type_activator
            , 'activator_scope': self.activator.scope
            , 'activator_operation': self.activator.operation_name
            , 'activator_sentry': 'none' if self.activator.active_condition is None else self.activator.active_condition
            , 'learner_type': self.type_learner
            , 'paramer_num': len(self.args_learner)
            , 'learning_args': self._dao_learner()
        }

    # 页面可以追踪结果
    def execute_clues(self):
        executor_status = 0
        if self.data:
            executor_status += 1
        if self.learner.loss.info:
            executor_status += 1
        if self.is_active:
            executor_status += 1
        self._layer_execute_result['data_learner'] = self.data
        self._layer_execute_result['result_loss'] = self.unpack(self.learner.loss.info)
        self._layer_execute_result['result_activator'] = self.unpack(self.activator.activition.get(True, []))
        self._layer_execute_result['result_activator_no'] = self.unpack(self.activator.activition.get(False, []))
        self._layer_execute_result['activator_status'] = self.activator.is_activity
        self._layer_execute_result['executor_status'] = executor_status

    @property
    def layer_execute_result(self):
        self.execute_clues()
        return self._layer_execute_result

    # 根据配置确认页面上需要展示的字段
    def _get_show_columns(self):
        show_columns = []

        # field 属性中的字段都需要展示
        for key in self.args_learner:
            if 'field' in key:
                show_columns.extend(self._add_field(self.args_learner[key]))
        for key in self.args_learner.get('op_args', {}):
            if 'field' in key:
                show_columns.extend(self._add_field(self.args_learner['op_args'][key]))

        # suffix 属性会生成一些拼接字段名称，需要展示
        _to_suffix = []
        suffix = self.args_learner.get('suffix')
        if suffix is None:
            suffix = {'join': '_suffix',
                      'look_up': '_join',
                      'compare': '_compare',
                      'compare_with_self': '_suffix',
                      'record_neighbor': 'Before',
                      'join_every_interval': '_inter',
                      'build_js_remark': '_'}.get(self.type_learner)
        if suffix:
            for key in self.args_learner:
                if key in {'field', 'fields', 'select_fields'}:
                    _to_suffix.extend(self._add_field(self.args_learner[key]))
            show_columns.extend([v + suffix for v in _to_suffix])

        # 特殊的learner会产生一些有意义的字段，需要展示
        learner_op = self.args_learner.get('learner_op', '')
        if not learner_op:
            pass
        elif learner_op == 'similarity_string':
            show_columns.extend(['similarity', 'same_sens'])
        elif learner_op == 'match_entity_time':
            show_columns.extend(['time_desc', 'continuedTimeDesc'])
        elif learner_op == 'match_by_body_feature':
            for field in self.args_learner.get('fields', []):
                show_columns.extend((f'_{field}_body', f'_{field}_clinic'))

        if self.type_learner == 'regex':
            show_columns.extend(['reg_entity', 'reg_matched'])
        elif self.type_learner in {'entity_position', 'entity_regex'}:
            show_columns.extend(['ac_matched', 'all_ac_matched'])
        elif self.type_learner == 'match_postcode':
            show_columns.append('right_postcode')
        elif self.type_learner == 'periodicity_record' or self.type_learner == 'record_by_day_and_match':
            show_columns.append('periodicity_miss_time')
        elif self.type_learner == 'build_js_remark':
            show_columns.extend(('deadline', 'timeout'))
        return list(set(show_columns))

    # 根据配置确认页面上需要展示的字段（影响前一个节点）
    def _get_show_columns_forward(self):
        show_columns = []
        if 'fields' in self.args_learner:
            show_columns.extend(self._add_field(self.args_learner['fields']))
        if self.type_learner in {'periodicity_record', 'drop_too_short'}:
            for field in ['extra_fields', 'target_field']:
                if not self.args_learner.get(field):
                    continue
                show_columns.extend(self._add_field(self.args_learner[field]))
        if self.args_learner.get('learner_op', '') == 'match_by_body_feature':
            for field in self.args_learner.get('fields', []):
                show_columns.extend((f'_{field}_body', f'_{field}_clinic'))
        return list(set(show_columns))

    # 取查因辅助信息，逐个节点往下查找，直到发现预设的问题
    def get_debug_info(self):
        self.show_debug_pre = False
        self.show_debug = False
        for layer in self.layers_pre_data + self.layers_pre_active + self.layers_pre_inactive:
            if layer.show_debug is True or layer.show_debug_pre:
                self.show_debug_pre = True
                break

        if not self.show_debug_pre:
            debug_info = self.layer_debug_info.get(self.is_active)
            if debug_info:
                self.show_debug = True
                return debug_info

        if self.is_active and self.layer_debug_info.get('always'):
            return self.layer_debug_info['always']
    # ----------------------------------------------------------------------------------------------------------------
    # 以下函数不暴露在类外部，大多是一些功能的具体实现
    # ----------------------------------------------------------------------------------------------------------------
    # 判定是否激活并且更新data数据
    def _is_activate(self):
        if self.activator.is_activity:
            self.is_active = True
            data = self.activator.activition[True]
            if type(data) == dict:
                self.data.append(data)
            elif type(data) == list:
                self.data.extend(data)

    @classmethod
    def _add_field(cls, fields):
        output = []
        if isinstance(fields, str):
            output.append(fields)
        elif isinstance(fields, list):
            for field in fields:
                output.extend(cls._add_field(field))
        return output

    def _gen_debug_info(self):
        debug_info = {}
        if self.type_learner == 'regex':
            if self.args_learner.get('field') == 'title_flyPro':
                debug_info[False] = '该规则使用了文书标题，profile_API 必须选择 mc(recordData)' \
                                    '若标题缺失或与实际不符，请检查 mt_patient_progress.progress_title_name 是否接入正确'
        return debug_info

    def unpack(self, list_obj):
        result = []
        for res in list_obj:
            if type(res) == list:
                result = [*result, *res]
            else:
                result.append(res)
        return result

    # 检查参数是否合理
    def _check_args(self, type_loss, type_inter, args_all, args_type, types_matchine):
        # 跳过 Layer_Bool 类的参数检查
        if self.name_class.startswith('Layer_Bool'):
            return
            
        type_arg = f'{type_inter}_{type_loss}'

        if type_inter not in types_matchine[type_loss]:
            print(f'TypeInter: "{type_inter}" can\'t concat with Loss: "{type_loss}"')
            if type_inter not in types_matchine[type_loss]:
                raise ValueError(f'{self.name_layer} {self.name_class} {type_inter} is not in {types_matchine[type_loss]}')
        if type_arg not in args_type:
            raise ValueError(f'Learner: "{type_arg}" is not in Learner List: "{args_type.keys()}"')
        for key in args_all:
            if key not in args_type[type_arg]:
                raise ValueError(f'Arg Key: "{key}" not in Learner: "{type_arg}" kwargs: {args_type[type_arg]}')

    def _post_layers(self):
        for layer in self.layers_pre_data:
            if self not in layer.layers_post_data:
                layer.layers_post_data.append(self)

    def _interpreter_activator(self, type_loss, type_activator, activator_args):
        # 定义激活函数形式
        self.activator = Activity(type_loss, type_activator, **activator_args)

    def _interpreter_learner(self, learner_args):
        # 构造学习器的参数
        args_learning = {'data': [layer.data for layer in self.layers_pre_data], **learner_args}
        # 初始化学习方法
        self.learner.init_args(args_learning)

    def _dao_learner(self):
        learning_args = []
        for arg_l in self.args_learner:
            show_arg_learner = {}
            show_str = str(self.args_learner[arg_l])
            show_type = type(self.args_learner[arg_l]).__name__
            if arg_l == 'regex_dic' and show_type == 'dict':
                show_type = 'dict_set_str'
                for reg_key, reg_value in self.args_learner[arg_l].items():
                    show_type = 'dict_list_re' if type(reg_value) == list and type(reg_value[0]) == _type_re else 'dict_list_str'
                    show_arg_learner[reg_key] = reg_value if type(reg_value) == set else [cp.pattern if type(cp) == _type_re else cp for cp in reg_value]
                show_str = str(show_arg_learner)
            if arg_l == 'maps' and show_type == 'NoneType':
                show_type = 'dict_set_str'
            learning_args.append([show_type, arg_l, self.dic_args_types.get(arg_l, ''), show_str])
        return learning_args

    def use_field(self, target_field):
        """检查层中是否使用了某个字段"""
        for key in self.args_learner:
            if 'field' in key:
                fields = self._add_field(self.args_learner[key])
                if target_field in fields:
                    return True
        return False


class Layer(LayerBase):
    """通用Layer类"""
    pass
