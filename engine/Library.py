# -*- coding: utf-8 -*-
# @Time    : 2021/1/28 下午4:55
# @Author  : gaishi
# @Site    : 
# @File    : Library.py
# @Software: IntelliJ IDEA

from .Library import Lib
from .Library.time_utils import *
from .Library.string_utils import *
from .Library.math_utils import *
from .Library.regex_utils import *
from .Library.similarity_utils import *

# 注册所有函数
Lib.register(globals())
