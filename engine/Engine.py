# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Engine.py
# @Software: IntelliJ IDEA
import time

from .Input import *
from .Layer_Bool import *
from .Layer_Merge import *
from .Layer_Dropout import *
from .Layer_Compare import *
from .Layer_Calculate import *
from .Layer_Biz_DRG import Layer_Biz_DRG
from .Layer_Biz_JSQD import Layer_Biz_JSQD
from .Layer_Biz_CD import Layer_Biz_CD
from .Layer_Biz_CQC import *
from .Library import sum_all


class Engine:
    def __init__(self, engine_id, engine_name='', layers=None, engine_struct=None):
        self.engine_name = engine_name
        self.layers = []
        self.engine_struct = engine_struct if engine_struct is not None else {}
        self.rate_complete = 0
        self.rate_active = 0
        self.layer_complete = 0
        self.layer_active = 0
        self.layer_num = len(self.layers)
        self._id2layer = {}
        if layers:
            [self.add(v, False) for v in layers]
        self._check_layer_struct()

    def add(self, layer, check_struct=True):
        assert self.__class__.__name__ == 'Engine_Sequential'
        layer.id = f'node{len(self.layers)}'
        self.layers.append(layer)
        self.layer_num += 1
        self._id2layer[layer.id] = layer
        layer.struct_pass = None
        if check_struct:
            self._check_layer_struct(layer)

    def _check_layer_struct(self, layer=None, path=None):
        """检查节点拓扑结构是否存在问题"""
        if path is None:
            path = []

        if layer is None:
            for layer in self.layers:
                if isinstance(layer, Layer_Biz_CQC) or isinstance(layer, Layer_Biz_DRG) or isinstance(layer, Layer_Biz_JSQD):
                    self._check_layer_struct(layer, path=[])
            return

        if layer.struct_pass is not None:
            return

        if layer.id in path:
            raise AssertionError(f'节点 {layer.id} 存在循环引用！')

        pre_layers = []
        for _pre_layer in layer.layers_pre_data + layer.layers_pre_inactive + layer.layers_pre_active:
            if isinstance(_pre_layer, list):
                pre_layers.extend(_pre_layer)
            else:
                pre_layers.append(_pre_layer)

        for _pre_layer in pre_layers:
            if not _pre_layer.id:
                raise AssertionError(f'节点 {layer.id} 缺少输入节点！')
            if self._id2layer[_pre_layer.id] != _pre_layer:
                raise AssertionError(f'节点 {layer.id} 缺少输入节点！')
            self._check_layer_struct(_pre_layer, path + [layer.id])

        if layer.struct_pass is None:
            layer.struct_pass = True

    def _cleanup(self):
        self.rate_complete = 0
        self.layer_complete = 0
        self.layer_active = 0
        for layer in self.layers:
            layer.cleanup()

    def init_data(self, profiles, record, drg_record, mayson=None, recorgnize=None, RHOP=0):
        for layer in self.layers:
            if isinstance(layer, Input_Profile):
                layer.init_data(profiles)
            elif isinstance(layer, Input_Record):
                layer.init_data(record)
            elif isinstance(layer, Input_Mayson):
                layer.init_data(mayson)
            elif isinstance(layer, Input_DRG):
                layer.init_data(drg_record)
            elif isinstance(layer, Input_Recognize):
                layer.init_data(recorgnize)
            elif isinstance(layer, Input_Value):
                layer.init_data({'R-CHOP': RHOP})
            elif isinstance(layer, Input_Makeup):
                layer.init_data()

    def run(self):
        self._cleanup()
        for layer in self.layers:
            layer.execute()

            self.layer_complete += 1
            if layer.is_active:
                self.layer_active += 1

        self.rate_active = self.layer_active / self.layer_num
        self.rate_complete = self.layer_complete / self.layer_num

    @property
    def layer_execute_result(self):
        layer_execute_result = {}
        for layer in self.layers:
            layer_execute_result[layer.id] = layer.layer_execute_result
        return layer_execute_result

    # 获取业务层——病历质控的结果，可有多个业务结果
    def get_biz_cqc(self):
        cqc_list = []
        for layer in self.layers:
            if isinstance(layer, Layer_Biz_CQC):
                cqc_list.append(layer.get_biz_cqc_result())
        return cqc_list

    def get_layer_structs(self):
        if not self.engine_struct:
            for layer in self.layers:
                self.engine_struct[layer.id] = layer.get_layer_struct()
        return self.engine_struct

    # 获取各个节点需要展示在页面上的字段
    def get_show_columns(self):
        show_columns = {}
        for layer in self.layers:
            col = layer.show_columns
            if issubclass(layer.__class__, Input):
                for layers_post in layer.layers_post_data:
                    col.extend(layers_post.show_columns)
            else:
                for layers_post in layer.layers_post_data:
                    col.extend(layers_post.show_columns_forward)
            show_columns[layer.id] = list(set(col))
        return show_columns

    # 获取节点查因辅助信息
    def get_debug_info(self):
        debug_info = {}
        for layer in self.layers:
            if isinstance(layer, Layer_Biz_CQC) \
                    or isinstance(layer, Layer_Biz_DRG) \
                    or isinstance(layer, Layer_Biz_CD) \
                    or isinstance(layer, Layer_Biz_JSQD):
                continue
            layer_info = layer.get_debug_info()
            if layer_info:
                debug_info[layer.id] = layer_info
        return debug_info


# 函数式引擎
def _struct_to_args(struct_node):
    args_learner = {}
    for para_type, para_name, _, para_value in struct_node['learning_args']:

        if para_value == 'none' or para_value == 'None':
            para_value = None
        elif para_type.startswith('dict'):
            para_value = eval(para_value)
            if para_name == 'regex_dic':  # 正则表达式需要提前 compile
                # regex_dic 三种类型：dict_set_str dict_list_str dict_list_re，后两种使用长度来区分
                if para_type == 'dict_list_re':
                    import re
                    para_value = {_k: [re.compile(v, re.I) for v in para_value[_k]] for _k in para_value}
        elif para_type == 'list':
            para_value = eval(para_value)
        elif para_type == 'float':
            para_value = float(para_value)
        if para_type not in {'str', 'dict', 'list', 'float', 'dict_list_str', 'dict_list_re', 'dict_set_str'}:
            print(f'[Type] unknown para_type: <{para_type}>')
        args_learner[para_name] = para_value

    return {
        'name': struct_node['node_name']
        , 'layers_pre': [
            [f'node{index}' for index in struct_node['inputs']]
            , [[f'node{id}' for id in index] if type(index) == list else f'node{index}' for index in struct_node['dependencies'][1]]
            , [f'node{index}' for index in struct_node['dependencies'][2]]
        ]
        , 'type_loss': struct_node['loss_type']
        , 'type_learner': struct_node['learner_type']
        , 'type_activator': struct_node['activator_type']
        , 'args_learner': args_learner
        , 'args_activator': {
            'active_scope': struct_node['activator_scope']
            , 'active_op': struct_node['activator_operation']
            , 'active_sentry': None if struct_node['activator_sentry'] == 'null' else struct_node['activator_sentry']
        }
    }


class Engine_Factional(Engine):

    def __init__(self, engine_id, engine_name, engine_struct):
        self.layer_struct = engine_struct

        print(f'[Engine][F] {engine_name} initializing...')
        layers_dict, layers_sequence = self._execution_order(engine_struct)

        super().__init__(engine_id, engine_name, [layers_dict[layer] for layer in layers_sequence], engine_struct)

    def _execution_order(self, engine_struct):

        layers_dict = {}
        nodes_sequence = sorted(engine_struct, key=lambda x: int(x[4:]))

        for node in nodes_sequence:
            Layer = globals()[engine_struct[node]['node_type']]
            layer_args = _struct_to_args(engine_struct[node])
            layer_pre_active = None
            if len(layer_args['layers_pre'][1]) > 0 and type(layer_args['layers_pre'][1][0]) == list:
                layer_pre_active = [[layers_dict[node] for node in nodes] for nodes in layer_args['layers_pre'][1]]
            else:
                layer_pre_active = [layers_dict[node] for node in layer_args['layers_pre'][1]]

            layer_args['layers_pre'] = [
                [layers_dict[node] for node in layer_args['layers_pre'][0]]
                , layer_pre_active
                , [layers_dict[node] for node in sorted(layer_args['layers_pre'][2], reverse=True)]
            ]
            layer = Layer(**layer_args)
            layer.id = node
            layers_dict[node] = layer

        return layers_dict, nodes_sequence

    # 有向无环森林的拓扑结构
    @staticmethod
    def _DAG_topological(graph):
        """
        {
        node_x: {in:N, outs:[node_y, node_z]}
        'in_zeros': []
        }
        :param graph:
        :return:
        """

        def update_graph(graph):
            for node in graph['in_zeros']:
                graph[node]['in'] -= 1
                if graph[node]['in'] == 0:
                    graph['in_zeros'].append(node)

        node_sequences = []
        node_sequences += sorted(graph['in_zeros'].copy())
        graph['in_zeros'].clear()
        update_graph(graph)
        while len(graph['in_zeros']) > 0:
            # 更新node_sequences
            node_sequences += sorted(graph['in_zeros'].copy())
            # 删除需要pop的node
            graph['in_zeros'].clear()
            # 更新图
            update_graph(graph)


    # 有向无环 树的拓扑结构
    @staticmethod
    def _DAG_topological_sort(engine_struct):
        """该方法不会让孤立节点运行，因为设计上没必要
        :param engine_struct:
        :return:
        """
        # 顺序执行队列
        layers_sequence = []
        # 胜出，已经进入执行队列
        layers_victor = set()
        # 候选者队列，前置结点被依赖，等待前置处理完成
        layers_candidates = []
        # 起始节点
        layer_start = list(engine_struct.keys())[0]
        layers_candidates.append(layer_start)
        while layers_candidates:
            node_candidate = layers_candidates[-1]
            # 父节点从inputs 改成 dependencies
            parents = [f'node{index}' for index in set(sum_all(engine_struct[node_candidate]['dependencies']))]
            children = [f'node{index}' for index in engine_struct[node_candidate]['outputs']]
            # 无父节点或父节点全部进队列，无需回溯
            if len(parents) == 0 or sum([0 if p in layers_victor else 1 for p in parents]) == 0:
                layers_sequence.append(node_candidate)
                layers_victor.add(node_candidate)
                layers_candidates.remove(node_candidate)
                for node in children:
                    if node not in layers_victor:
                        layers_candidates.append(node)
                continue
            else:
                # 父节点需要进队列，需要回溯
                for node in parents:
                    if node not in layers_victor:
                        layers_candidates.append(node)
            for node in children:
                if node not in layers_victor:
                    layers_candidates.insert(0, node)

        return layers_sequence


# 贯序引擎
class Engine_Sequential(Engine):

    def __init__(self, name='', layers=None):
        print(f'[Engine][S] {name} initializing...')
        super().__init__('', name, layers)
