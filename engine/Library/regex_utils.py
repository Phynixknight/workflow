# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : regex_utils.py
# @Software: PyCharm
import re


type_compile = type(re.compile(''))


def learner_find_content(content, regexes):
    """
    正则匹配时，content转成string，非正则匹配时，content按照原始格式
    :param content:
    :param regexes:
    :return:
    """
    matched = []
    if type(regexes) == list:
        if not isinstance(content, str):  # 接下来是正则，先将内容处理成文本
            content = str(content)
        for rg in regexes:
            if type(rg) == str:
                if rg in content:
                    matched.append(rg)
            else:
                matched.extend(re.findall(rg, content))
    elif type(regexes) == set:
        if isinstance(content, list):
            for ct in content:
                if ct in regexes:
                    matched.append(ct)
        elif content in regexes:
            matched.append(content)
    else:
        assert type(regexes) in {set, list}
    return matched


def learner_find_content_with_pattern(content, regexes):
    # todo() 测试添加一个列表变量后对性能的影响，再决定是否和 learner_find_content 合并
    matched = []
    matched_pattern = []
    if type(regexes) == list:
        if not isinstance(content, str):
            content = str(content)
        for rg in regexes:
            if type(rg) == str:
                if rg in content:
                    matched.append(rg)
                    matched_pattern.append(rg)
            else:
                _match = re.findall(rg, content)
                if _match:
                    matched.extend(_match)
                    matched_pattern.append(rg)
    else:
        assert type(regexes) in {list}
    return matched, matched_pattern


def learner_scope_content(content, scopes):
    """

    :param content:
    :param scopes:
    :return:
    """
    matched = []
    assert type(scopes) == list
    for scope in scopes:
        assert len(scope) == 2
        scope_min = scope[0]
        scope_max = scope[1]
        if scope_min <= content <= scope_max:
            matched.append(scope)
    return matched


def learner_replace_content(content, regexes, rep='', strs_replaced=None):
    str_replace = content
    strs_replaced = [] if strs_replaced is None else strs_replaced
    if type(regexes) == list:
        for rg in regexes:
            if type(rg) == str:
                if rg in str_replace:
                    str_replace = str_replace.replace(rg, rep)
                    strs_replaced.append(rg)
            elif type(rg) == type_compile:
                strs_replaced += re.findall(rg, str_replace)
                str_replace = re.sub(rg, rep, str_replace)
    elif type(regexes) == dict:
        for entity in regexes:
            str_replace, strs_replaced = learner_replace_content(str_replace, regexes[entity], entity, strs_replaced)
    else:
        assert type(regexes) in {list, dict}
    return str_replace, strs_replaced
