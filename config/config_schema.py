# -*- coding: utf-8 -*-
# @Time    : 2024/10/01 10:00
# @Author  : gaishi
# @Site    : 
# @File    : config_schema.py
# @Software: PyCharm


class ConfigSchema:
    """配置模式定义，用于验证和生成配置"""
    
    @staticmethod
    def create_rule_config(name, description=None):
        """创建规则配置模板
        :param name: 规则名称
        :param description: 规则描述
        :return: 配置字典
        """
        return {
            "name": name,
            "description": description or "",
            "config_types": [],  # 配置类型列表
            "config_canvas": [],  # 画布配置
            "config_layers": [],  # 层配置
            "config_details": {}  # 详细配置
        }

    @staticmethod
    def create_layer_config(name, layer_type, inputs=None, outputs=None, dependencies=None, **kwargs):
        """创建层配置模板
        :param name: 层名称
        :param layer_type: 层类型
        :param inputs: 输入节点列表
        :param outputs: 输出节点列表
        :param dependencies: 依赖节点列表
        :param kwargs: 其他参数
        :return: 层配置字典
        """
        return {
            "name": name,
            "type": layer_type,
            "inputs": inputs or [],
            "outputs": outputs or [],
            "dependencies": dependencies or [],
            **kwargs
        }

    @staticmethod
    def create_canvas_config(rows):
        """创建画布配置模板
        :param rows: 行配置列表
        :return: 画布配置字典
        """
        return rows

    @staticmethod
    def validate_config(config):
        """验证配置是否合法
        :param config: 配置字典
        :return: (是否合法, 错误信息)
        """
        if not isinstance(config, dict):
            return False, "配置必须是字典"
        
        required_fields = ["name"]
        for field in required_fields:
            if field not in config:
                return False, f"缺少必填字段: {field}"
        
        if "config_canvas" in config and not isinstance(config["config_canvas"], list):
            return False, "config_canvas 必须是列表"
        
        if "config_layers" in config and not isinstance(config["config_layers"], list):
            return False, "config_layers 必须是列表"
        
        if "config_details" in config and not isinstance(config["config_details"], dict):
            return False, "config_details 必须是字典"
        
        return True, "配置合法"
