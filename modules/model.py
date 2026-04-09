# -*- coding: utf-8 -*-

import os
import json
import re

class ModelManager:
    """数学模型管理器"""
    
    CONFIG_FILE = 'uncertainty_config.json'
    
    def __init__(self):
        self.model = None
        self.variables = {}
        self._load_config()
    
    def _load_config(self):
        """加载配置文件"""
        if os.path.exists(self.CONFIG_FILE):
            try:
                with open(self.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self.model = config.get('model')
                    self.variables = config.get('variables', {})
            except Exception as e:
                print(f"加载配置文件失败: {e}")
    
    def _save_config(self):
        """保存配置文件"""
        config = {
            'model': self.model,
            'variables': self.variables
        }
        try:
            with open(self.CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"保存配置文件失败: {e}")
    
    def set_model(self, model_expression):
        """设置数学模型表达式
        
        Args:
            model_expression (str): 数学模型表达式，例如 "a * b + c"
        
        Raises:
            ValueError: 当模型表达式无效时
        """
        # 验证模型表达式是否有效
        if not model_expression or not model_expression.strip():
            raise ValueError("模型表达式不能为空")
        
        # 简单的语法检查 - 使用compile来检查语法是否正确
        try:
            compile(model_expression, '<string>', 'eval')
        except SyntaxError as e:
            raise ValueError(f"模型表达式语法错误: {str(e)}")
        
        self.model = model_expression
        self._save_config()
    
    def add_variable(self, name, value, uncertainty):
        """添加变量及其不确定度
        
        Args:
            name (str): 变量名
            value (float): 变量值
            uncertainty (float): 标准不确定度
        
        Raises:
            ValueError: 当参数无效时
        """
        if not name or not name.strip():
            raise ValueError("变量名不能为空")
        
        if not isinstance(value, (int, float)):
            raise ValueError("变量值必须是数字")
        
        if not isinstance(uncertainty, (int, float)) or uncertainty < 0:
            raise ValueError("不确定度必须是非负数字")
        
        # 验证变量名是否合法
        if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', name):
            raise ValueError("变量名必须以字母或下划线开头，只能包含字母、数字和下划线")
        
        self.variables[name] = (value, uncertainty)
        self._save_config()
    
    def remove_variable(self, name):
        """移除变量
        
        Args:
            name (str): 变量名
        """
        if name in self.variables:
            del self.variables[name]
            self._save_config()
    
    def clear(self):
        """清除所有配置"""
        self.model = None
        self.variables = {}
        if os.path.exists(self.CONFIG_FILE):
            os.remove(self.CONFIG_FILE)
    
    def get_variable_names(self):
        """获取所有变量名列表"""
        return list(self.variables.keys())
    
    def get_model_variables(self):
        """从模型表达式中提取变量名"""
        if not self.model:
            return []
        
        # 使用正则表达式提取变量名
        pattern = r'\b[a-zA-Z_][a-zA-Z0-9_]*\b'
        tokens = re.findall(pattern, self.model)
        
        # 过滤掉Python内置函数和关键字
        builtins = {'abs', 'round', 'pow', 'sqrt', 'sin', 'cos', 'tan', 
                   'log', 'exp', 'pi', 'e', 'max', 'min'}
        keywords = {'and', 'or', 'not', 'if', 'else', 'for', 'while', 'def', 'class'}
        
        return [token for token in tokens 
                if token not in builtins and token not in keywords]
    
    def validate_model(self):
        """验证模型是否完整（所有变量都已定义）"""
        if not self.model:
            return False, "模型未设置"
        
        model_vars = self.get_model_variables()
        defined_vars = set(self.variables.keys())
        
        missing_vars = [var for var in model_vars if var not in defined_vars]
        
        if missing_vars:
            return False, f"缺少变量: {', '.join(missing_vars)}"
        
        return True, "模型验证通过"