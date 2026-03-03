# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : similarity_utils.py
# @Software: PyCharm


def _lib_str_2_set(dc, field_org, field_new, strip):
    content = dc.get(field_org, '')
    if field_new in dc:
        return dc[field_new], content
    st = set([content[i: i + strip] for i in range(len(content) - strip + 1) if '\n' not in content[i: i+strip]])
    dc[field_new] = st
    return st, content


def _get_rate(set_inter, set_sens, sens_raw, strip):
    if len(sens_raw) > 30 and len(set_sens) >= 1:
        return len(set_inter) / len(set_sens)
    elif sens_raw:
        slip = [1 for i in range(strip)]
        same = [0 for i in range(len(sens_raw))]
        for i in range(len(sens_raw)):
            if sens_raw[i:i+strip] in set_inter:
                same[i: i+strip] = slip
        return sum(same) / len(sens_raw)
    else:
        return 0


def _get_same_sens(set_inter, sens, strip):
    # 用于高亮提示
    result = []
    _sens_growth = ''
    for i in range(len(sens) - strip + 1):
        _slice = sens[i: i+strip]
        if _slice in set_inter:
            if _sens_growth:
                _sens_growth += _slice[-1]
            else:
                _sens_growth = _slice
        elif _sens_growth:
            result.append(_sens_growth)
            _sens_growth = ''
    if _sens_growth:
        result.append(_sens_growth)
    return result


def learner_similarity_string(dic1, field1, dic2, field2, strip=2, floor=None, top=None, mode='ban_sub'):
    """
    字符串相似度
    :param dic1:
    :param field1:
    :param dic2:
    :param field2:
    :param strip: 连续 strip 个字符相同时认为该段文本相同
    :param floor: 相似比例下限，None代表没有下限
    :param top:   相似比例上限，None代表没有上限
    :param mode:  left：左侧文书的占比为准，right：右侧文书占比为准，
                    ban_sub：左右中较大的那个比例为准，A 包含 B 时，会触发上限提示
                    allow_sub 较小的比例为准，A 包含 B 时，不会触发上限提示。仅当 A与B 互相重合都很高时才提示。
    :return:
    """
    set_from, content_from = _lib_str_2_set(dic1, field1, f'{field1}_hash_{strip}', strip)
    set_to, content_to = _lib_str_2_set(dic2, field2, f'{field2}_hash_{strip}', strip)
    if not content_from or not content_to:
        return False
    set_inner = set()
    if not set_from or not set_to:
        if content_from in content_to:
            rate = 1.
            set_inner = {content_from}
        elif content_to in content_from:
            rate = 1.
            set_inner = {content_to}
        else:
            rate = 0.
    else:
        set_inner = set_from.intersection(set_to)
        rate1 = _get_rate(set_inner, set_from, dic1.get(field1, ''), strip)
        rate2 = _get_rate(set_inner, set_to, dic2.get(field2, ''), strip)

        if mode == 'ban_sub':
            rate = max(rate1, rate2)
        elif mode == 'allow_sub':
            rate = min(rate1, rate2)
        elif mode == 'left':
            rate = rate1
        elif mode == 'right':
            rate = rate2
        else:
            rate = max(rate1, rate2)

    rate_show = f'{rate:.3f}'
    if rate_show > dic1.get('similarity', ''):
        dic1['similarity'] = rate_show
    if rate_show > dic2.get('similarity', ''):
        dic2['similarity'] = rate_show

    if learner_value_scope(rate, floor, top):
        if rate_show == dic1.get('similarity', ''):
            dic1['same_sens'] = _get_same_sens(set_inner, content_from, strip)
        if rate_show == dic2.get('similarity', ''):
            dic2['same_sens'] = _get_same_sens(set_inner, content_to, strip)
        return True
    return False


def learner_similarity_list(list_from, list_to, pattern='intersect'):
    """列表相似度"""
    if not list_to: return False
    assert type(list_to) != str
    if pattern == 'intersect':
        inter = list(set(list_from).intersection(set(list_to)))
    elif pattern == 'inner':
        inter = [x for x in list_from for y in list_to if x in y or y in x]
    res = True if len(inter) > 0 else False
    return res


def learner_match_by_dict(x, y, user_dict, default=False):
    """根据字典对两个值进行匹配"""
    if x in user_dict:
        if isinstance(y, list):
            return True if set(y) & set(user_dict[x]) else False
        else:
            return y in user_dict[x]
    return default


def learner_switch_by_dict(x, user_dict, default='same'):
    if default == 'same':
        return user_dict.get(x, x)
    else:
        return user_dict.get(x)


def type_format(value, type):
    if type != 'str' and not value:
        return None
    if type == 'float':
        if '/' in value or '-' in value or ' ' in value:
            return None
        return float(value)
    elif type == 'time2date':
        if len(value) < 10:
            return None
        return value[:10]
    return value


# 从math_utils模块导入learner_value_scope函数
from .math_utils import learner_value_scope
