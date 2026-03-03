# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : config_manager.py
# @Software: PyCharm
import json
import os


class ConfigManager:
    """配置管理器，负责加载、保存和管理静态图和动态图的配置"""
    def __init__(self, config_dir=None):
        """
        :param config_dir: 配置文件目录
        """
        self.config_dir = config_dir or os.path.join(os.path.dirname(__file__), 'configs')
        os.makedirs(self.config_dir, exist_ok=True)
        self.config_cache = {}

    def load_config(self, rule_code):
        """加载配置文件
        :param rule_code: 规则代码
        :return: 配置字典
        """
        if rule_code in self.config_cache:
            return self.config_cache[rule_code]

        config_file = os.path.join(self.config_dir, f'{rule_code}.json')
        if not os.path.exists(config_file):
            return {}

        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
            self.config_cache[rule_code] = config
            return config

    def save_config(self, rule_code, config):
        """保存配置文件
        :param rule_code: 规则代码
        :param config: 配置字典
        """
        config_file = os.path.join(self.config_dir, f'{rule_code}.json')
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        self.config_cache[rule_code] = config

    def get_rule_config(self, rule_code):
        """获取规则配置
        :param rule_code: 规则代码
        :return: 配置字典
        """
        return self.load_config(rule_code)

    def update_rule_config(self, rule_code, config):
        """更新规则配置
        :param rule_code: 规则代码
        :param config: 配置字典
        """
        self.save_config(rule_code, config)

    def delete_rule_config(self, rule_code):
        """删除规则配置
        :param rule_code: 规则代码
        """
        config_file = os.path.join(self.config_dir, f'{rule_code}.json')
        if os.path.exists(config_file):
            os.remove(config_file)
        if rule_code in self.config_cache:
            del self.config_cache[rule_code]

    def list_rules(self):
        """列出所有规则
        :return: 规则代码列表
        """
        rules = []
        for file_name in os.listdir(self.config_dir):
            if file_name.endswith('.json'):
                rule_code = file_name[:-5]
                rules.append(rule_code)
        return rules
