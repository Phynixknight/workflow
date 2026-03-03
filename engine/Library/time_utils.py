# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : time_utils.py
# @Software: PyCharm
import datetime
import time


time_unit_conversion = {
    # 'days': 24 * 60 * 60
    'hours': 60 * 60
    , 'mins': 60
    , 'seconds': 1
}


def learner_datetime_strp(time_str, from_format=None):
    """时间字符串转换为time_struct格式，方便后续处理"""
    if from_format is None:
        time_str = time_str.replace('T', ' ')
        from_format = '%Y%m%d' if len(time_str) == 8 and '-' not in time_str \
            else '%Y-%m-%d' if len(time_str) == 10 \
            else '%Y-%m-%d %H:%M' if len(time_str) == 16 \
            else '%Y-%m-%d %H:%M:%S'
        from_format += '.%f' if '.' in time_str else ''
    date_time = datetime.datetime.strptime(time_str, from_format)
    return date_time


def learner_time_str_delta(time_str1, time_str2, unit='seconds'):
    """
    time_unit = time1 - time2
    :param time_str1:
    :param time_str2:
    :param unit:
    :return:
    """
    diff = datetime.timedelta.max
    if not time_str1 or not time_str2:
        return str(diff)

    if unit in time_unit_conversion:
        datetime1 = learner_datetime_strp(time_str1)
        datetime2 = learner_datetime_strp(time_str2)
        diff = datetime1 - datetime2
        neg = -1 if datetime1 < datetime2 else 1

        diff_seconds = diff.total_seconds()
        diff_seconds = neg * diff_seconds
        diff_time = diff_seconds // time_unit_conversion[unit]
        diff_time = f'{diff_time}' if neg == 1 else f'-{diff_time}'
    elif unit == 'days':
        datetime1 = learner_datetime_strp(time_str1[0:10])
        datetime2 = learner_datetime_strp(time_str2[0:10])
        diff = datetime1 - datetime2
        diff_days = diff.days + 1 if diff.days == 0 else diff.days
        diff_time = str(diff_days)
    return str(diff_time)


def learner_date_str_to_seconds(time_str, default_value=None):
    """时间字符串转成1970年1月1号 8点(东八区)以来的秒数
    失败：None
    """
    date_time = default_value
    if time_str:
        date_time = learner_datetime_strp(time_str)
        date_time = date_time.timestamp()
    return date_time


def learner_time_str_format(time_str, to_format='%Y-%m-%d', from_format=None):
    """时间转换为指定格式(2019-1-1 13:13:12)('%Y-%m-%d %H:%M:%S') -> (2019-01-01)('%Y-%m-%d')"""
    if time_str:
        date_time = learner_datetime_strp(time_str, from_format)
        date_time = datetime.datetime.strftime(date_time, to_format)
        return date_time
    return ''


def learner_time_scope(time_str_1, time_str_2, floor=None, top=None, unit='seconds', larger=None, less=None):
    """
    检查时间 time_str_2 是否在时间 time_str_1 的某个范围内 floor(seconds), top(seconds)
    time1 <= time2 + less
    time1 >= time2 + larger
    time1 + floor <= time2 <= time1 + top
    """
    time_diff = None
    if time_str_1 and time_str_2:
        time_1_s = learner_datetime_strp(time_str_1)
        time_2_s = learner_datetime_strp(time_str_2)
        if unit in {'years', 'year'}:
            time_diff = time_2_s.year - time_1_s.year
        elif unit in {'months', 'month'}:
            time_diff = (time_2_s.year - time_1_s.year) * 12 + (time_2_s.month - time_1_s.month)
        elif time_1_s.year > 1970 and time_2_s.year > 1970:
            # time_struct的减法与数值减法的结果正负值相反
            if unit in {'days', 'day'}:
                time_diff = (time_2_s - time_1_s).days
            elif unit in {'hours', 'hour'}:
                time_diff = (time_2_s - time_1_s).total_seconds() / 3600
            elif unit in {'seconds', 'second'}:
                time_diff = (time_2_s - time_1_s).total_seconds()
            else:
                print(f'[Error] unknown time unit: <{unit}> in <run learner_time_scope>')
                return False
        else:
            print(f'[date error] time is earlier then 1970-0-0')
    if time_diff:
        top = -larger if larger is not None else top
        floor = -less if less is not None else floor
        top = float(top) if top is not None else top
        floor = float(floor) if floor is not None else floor
        return learner_value_scope(time_diff, floor, top)
    return False


def learner_time_scope_cache(dic1, field1, dic2, field2, larger=None, less=None,
                             unit='day', ignore_tail=False,
                             unit_b=None, ignore_tail_b=None,
                             cache_pos='dic2',
                             larger_equal=True, less_equal=True,
                             less_fields=None, larger_fields=None,):
    """效果基本与time_scope相同，
    1.只对其中一个数据进行时间的序列化，且利用缓存
    2.cache_pos 选择数据较少的那列,如 出院时间/入院时间 等时，加速效果较明显
    3.要求时间的格式为标准格式
    cache_pos: dic1/dic2 缓存放在1还是2中
    ignore_tail: 是否忽略小于精度的单位
    """
    unit_b = unit if unit_b is None else unit_b
    ignore_tail_b = ignore_tail if ignore_tail_b is None else ignore_tail_b

    for delta, fields, compare_op, equal_result, _unit, _ignore_tail in (
            (less, less_fields, lambda x, y: x <= y, less_equal, unit, ignore_tail),
            (larger, larger_fields, lambda x, y: x >= y, larger_equal, unit_b, ignore_tail_b)
    ):
        if delta is None:
            continue
        _field1, _field2 = fields if fields else (field1, field2)
        time1 = base_get_cache_time(dic1, _field1, -delta, _unit, cache_pos == 'dic1', _ignore_tail)
        time2 = base_get_cache_time(dic2, _field2, delta, _unit, cache_pos == 'dic2', _ignore_tail)
        if not time1 or not time2:
            return False
        elif not compare_op(time1, time2):
            return False
        elif time1 == time2:
            return equal_result
    return True


def base_get_cache_time(data, field, delta, unit, use_delta, ignore_tail):
    _time = data.get(field)
    if not _time:
        return None

    if delta and use_delta:
        cache_key = f"{field}_{int(delta)}_{unit}"
        _time = Lib.get_from_cache(data, cache_key, lambda: learner_use_data_delta(_time, delta, unit))
    elif 'T' in _time:
        _time = _time.replace('T', ' ')
        data[field] = _time

    if ignore_tail:
        if unit[:3] == 'day':
            return _time[:10]
        elif unit[:4] == 'hour':
            return _time[:13]
        elif unit[:4] == 'year':
            return _time[:4]
    return _time


def learner_use_data_delta(input_time, delta_time, unit, from_format=None, out_format=None, cache=None):
    if cache and input_time in cache:
        new_time = cache[input_time]
    elif unit[:4] == 'year':
        new_time = int(input_time[:4]) + delta_time
    else:
        new_time = learner_datetime_strp(input_time, from_format=from_format)
        if cache is not None:
            cache[input_time] = new_time

    if unit[:3] == 'day':
        new_time += datetime.timedelta(days=+delta_time)
    elif unit[:4] == 'hour':
        new_time += datetime.timedelta(hours=+delta_time)
    elif unit[:4] == 'year':
        return str(new_time) + input_time[4:]
    elif unit[:3] == 'min':
        new_time += datetime.timedelta(minutes=+delta_time)
    elif unit[:3] == 'sec':
        new_time += datetime.timedelta(minutes=+delta_time)
    elif unit == 'timedelta':
        new_time += delta_time
    else:
        return
    if out_format:
        return new_time.strftime(out_format)
    return new_time.strftime('%Y-%m-%d %H:%M:%S')


def operation_time_format_to_strptime(dt):
    '''
    datetime转时间戳
    :param dt:
    :return:
    '''
    # 统一日期格式为  0000-00-00
    dt = dt.replace('.', '-')
    dt = dt.replace('~', '-')
    dt = dt.replace('/', '-')
    dt = dt.replace('年', '-')
    dt = dt.replace('月', '-')
    # 转格式为时间戳
    tt = time.strptime(dt, "%Y-%m-%d")
    return tt


def learner_match_time_in_content(time_str, content):
    if time_str in content:
        return True
    if time_str.replace('余', '').replace('个', '') in content.replace('余', '').replace('个', ''):
        return True
    return False


# 从Lib模块导入get_from_cache函数
from .Lib import Lib
