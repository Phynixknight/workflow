# -*- coding: utf-8 -*-
# @Time    : 2021/1/13 下午3:36
# @Author  : gaishi
# @Site    : 
# @File    : Activity.py
# @Software: IntelliJ IDEA


class Activity:
    # 定义激活函数的注册结构
    types_activator = {
        'list_dict': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry', 'custom']
        , 'list_tuple_double': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
        , 'list_tuple_triple': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
        , 'dict': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
        , 'int': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
        , 'bool': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
        , 'float': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
        , 'string': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
        , 'none': ['satisfy', 'satisfy_sentry', 'satisfy_not', 'satisfy_not_sentry']
    }

    # 定义激活函数的参数检查结构
    args_check_activator = {
        'satisfy_list_dict': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_list_dict': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_list_dict': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_list_dict': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'custom_list_dict': {'active_scope': str, 'active_op': str, 'active_condition': str}

        , 'satisfy_list_tuple_double': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_list_tuple_double': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_list_tuple_double': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_list_tuple_double': {'active_scope': str, 'active_op': str, 'active_sentry': str}

        , 'satisfy_list_tuple_triple': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_list_tuple_triple': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_list_tuple_triple': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_list_tuple_triple': {'active_scope': str, 'active_op': str, 'active_sentry': str}

        , 'satisfy_dict': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_dict': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_dict': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_dict': {'active_scope': str, 'active_op': str, 'active_sentry': str}

        , 'satisfy_int': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_int': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_int': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_int': {'active_scope': str, 'active_op': str, 'active_sentry': str}

        , 'satisfy_bool': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_bool': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_bool': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_bool': {'active_scope': str, 'active_op': str, 'active_sentry': str}

        , 'satisfy_float': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_float': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_float': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_float': {'active_scope': str, 'active_op': str, 'active_sentry': str}

        , 'satisfy_string': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_string': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_string': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_string': {'active_scope': str, 'active_op': str, 'active_sentry': str}

        , 'satisfy_none': {'active_scope': str, 'active_op': str}
        , 'satisfy_sentry_none': {'active_scope': str, 'active_op': str, 'active_sentry': str}
        , 'satisfy_not_none': {'active_scope': str, 'active_op': str}
        , 'satisfy_not_sentry_none': {'active_scope': str, 'active_op': str, 'active_sentry': str}
    }

    # 定义激活函数的具体实现
    @classmethod
    def register(cls):
        return cls.types_activator, cls.args_check_activator, cls

    def __init__(self, type_loss, type_activator, **kwargs):
        self.type_loss = type_loss
        self.type_activator = type_activator
        self.scope = kwargs.get('active_scope', 'any')
        self.operation_name = kwargs.get('active_op', 'satisfy')
        self.active_condition = kwargs.get('active_sentry', None)

        # 初始化激活器的状态
        self.is_activity = False
        self.activition = {}

    def init(self, loss):
        self.loss = loss
        self.is_activity = False
        self.activition = {}

    def cleanup(self):
        self.is_activity = False
        self.activition = {}

    def active(self):
        if self.type_activator == 'satisfy':
            self._satisfy()
        elif self.type_activator == 'satisfy_sentry':
            self._satisfy_sentry()
        elif self.type_activator == 'satisfy_not':
            self._satisfy_not()
        elif self.type_activator == 'satisfy_not_sentry':
            self._satisfy_not_sentry()
        elif self.type_activator == 'custom':
            self._custom()

    def _satisfy(self):
        if self.type_loss == 'list_dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = [v for v in self.loss.info if v]
                self.activition[False] = [v for v in self.loss.info if not v]
                self.is_activity = len(self.activition[True]) > 0
            elif self.operation_name == 'any':
                self.activition[True] = [v for v in self.loss.info if v]
                self.activition[False] = [v for v in self.loss.info if not v]
                self.is_activity = len(self.activition[True]) > 0
            elif self.operation_name == 'all':
                self.activition[True] = [v for v in self.loss.info if v]
                self.activition[False] = [v for v in self.loss.info if not v]
                self.is_activity = len(self.activition[False]) == 0
        elif self.type_loss == 'dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = self.loss.info if self.loss.info else []
                self.activition[False] = [] if self.loss.info else [{}]
                self.is_activity = bool(self.loss.info)
        elif self.type_loss == 'int':
            if self.operation_name == 'satisfy':
                self.activition[True] = [self.loss.info] if self.loss.info > 0 else []
                self.activition[False] = [] if self.loss.info > 0 else [self.loss.info]
                self.is_activity = self.loss.info > 0
        elif self.type_loss == 'bool':
            if self.operation_name == 'satisfy':
                self.activition[True] = [self.loss.info] if self.loss.info else []
                self.activition[False] = [] if self.loss.info else [self.loss.info]
                self.is_activity = self.loss.info
        elif self.type_loss == 'float':
            if self.operation_name == 'satisfy':
                self.activition[True] = [self.loss.info] if self.loss.info > 0 else []
                self.activition[False] = [] if self.loss.info > 0 else [self.loss.info]
                self.is_activity = self.loss.info > 0
        elif self.type_loss == 'string':
            if self.operation_name == 'satisfy':
                self.activition[True] = [self.loss.info] if self.loss.info else []
                self.activition[False] = [] if self.loss.info else [self.loss.info]
                self.is_activity = bool(self.loss.info)
        elif self.type_loss == 'none':
            if self.operation_name == 'satisfy':
                self.activition[True] = [] if self.loss.info else [{}]
                self.activition[False] = [self.loss.info] if self.loss.info else []
                self.is_activity = not self.loss.info

    def _satisfy_sentry(self):
        if self.type_loss == 'list_dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = [v for v in self.loss.info if v and self.active_condition in str(v)]
                self.activition[False] = [v for v in self.loss.info if not (v and self.active_condition in str(v))]
                self.is_activity = len(self.activition[True]) > 0
        elif self.type_loss == 'dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = self.loss.info if (self.loss.info and self.active_condition in str(self.loss.info)) else []
                self.activition[False] = [] if (self.loss.info and self.active_condition in str(self.loss.info)) else [{}]
                self.is_activity = bool(self.activition[True])

    def _satisfy_not(self):
        if self.type_loss == 'list_dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = [v for v in self.loss.info if not v]
                self.activition[False] = [v for v in self.loss.info if v]
                self.is_activity = len(self.activition[True]) > 0
        elif self.type_loss == 'dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = [] if self.loss.info else [{}]
                self.activition[False] = self.loss.info if self.loss.info else []
                self.is_activity = not self.loss.info
        elif self.type_loss == 'int':
            if self.operation_name == 'satisfy':
                self.activition[True] = [] if self.loss.info > 0 else [self.loss.info]
                self.activition[False] = [self.loss.info] if self.loss.info > 0 else []
                self.is_activity = self.loss.info <= 0
        elif self.type_loss == 'bool':
            if self.operation_name == 'satisfy':
                self.activition[True] = [] if self.loss.info else [self.loss.info]
                self.activition[False] = [self.loss.info] if self.loss.info else []
                self.is_activity = not self.loss.info
        elif self.type_loss == 'float':
            if self.operation_name == 'satisfy':
                self.activition[True] = [] if self.loss.info > 0 else [self.loss.info]
                self.activition[False] = [self.loss.info] if self.loss.info > 0 else []
                self.is_activity = self.loss.info <= 0
        elif self.type_loss == 'string':
            if self.operation_name == 'satisfy':
                self.activition[True] = [] if self.loss.info else [self.loss.info]
                self.activition[False] = [self.loss.info] if self.loss.info else []
                self.is_activity = not self.loss.info
        elif self.type_loss == 'none':
            if self.operation_name == 'satisfy':
                self.activition[True] = [self.loss.info] if self.loss.info else []
                self.activition[False] = [] if self.loss.info else [{}]
                self.is_activity = bool(self.loss.info)

    def _satisfy_not_sentry(self):
        if self.type_loss == 'list_dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = [v for v in self.loss.info if not (v and self.active_condition in str(v))]
                self.activition[False] = [v for v in self.loss.info if v and self.active_condition in str(v)]
                self.is_activity = len(self.activition[True]) > 0
        elif self.type_loss == 'dict':
            if self.operation_name == 'satisfy':
                self.activition[True] = [] if (self.loss.info and self.active_condition in str(self.loss.info)) else [{}]
                self.activition[False] = self.loss.info if (self.loss.info and self.active_condition in str(self.loss.info)) else []
                self.is_activity = not bool(self.activition[False])

    def _custom(self):
        # 自定义激活逻辑
        pass
