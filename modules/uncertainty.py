# -*- coding: utf-8 -*-

import math
from uncertainties import ufloat, std_dev
from uncertainties.unumpy import sin, cos, tan, log, exp, sqrt

class UncertaintyCalculator:
    """不确定度计算器"""
    
    def __init__(self, model_manager):
        self.model_manager = model_manager
    
    def calculate_result(self):
        """计算模型结果值
        
        Returns:
            float: 模型计算结果
        """
        if not self.model_manager.model:
            raise ValueError("模型未设置")
        
        # 构建变量字典
        variables = {}
        for var_name, (value, uncertainty) in self.model_manager.variables.items():
            variables[var_name] = value
        
        # 创建安全的命名空间
        safe_ns = {
            'math': math,
            'sqrt': math.sqrt,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log,
            'exp': math.exp,
            'pi': math.pi,
            'e': math.e,
            **variables
        }
        
        # 计算结果
        try:
            return eval(self.model_manager.model, {"__builtins__": {}}, safe_ns)
        except Exception as e:
            raise ValueError(f"计算结果失败: {str(e)}")
    
    def calculate_components(self):
        """计算不确定度分量
        
        Returns:
            dict: 各变量的不确定度分量
        """
        if not self.model_manager.model:
            raise ValueError("模型未设置")
        
        components = {}
        
        # 使用uncertainties库计算不确定度分量
        for var_name, (value, uncertainty) in self.model_manager.variables.items():
            # 创建带有不确定度的变量
            u_var = ufloat(value, uncertainty)
            
            # 构建变量字典，替换当前变量为带有不确定度的变量
            variables = {}
            for v_name, (v_value, v_uncertainty) in self.model_manager.variables.items():
                if v_name == var_name:
                    variables[v_name] = u_var
                else:
                    variables[v_name] = v_value
            
            # 创建安全的命名空间（使用uncertainties库的特殊函数处理不确定度）
            safe_ns = {
                'math': math,
                'sqrt': sqrt,
                'sin': sin,
                'cos': cos,
                'tan': tan,
                'log': log,
                'exp': exp,
                'pi': math.pi,
                'e': math.e,
                **variables
            }
            
            try:
                # 计算结果的不确定度
                result = eval(self.model_manager.model, {"__builtins__": {}}, safe_ns)
                components[var_name] = std_dev(result)
            except Exception as e:
                raise ValueError(f"计算变量 {var_name} 的不确定度分量失败: {str(e)}")
        
        return components
    
    def calculate_combined_uncertainty(self):
        """计算合成标准不确定度
        
        Returns:
            float: 合成标准不确定度
        """
        components = self.calculate_components()
        
        # 计算各分量的平方和并开方
        sum_of_squares = sum(component ** 2 for component in components.values())
        return math.sqrt(sum_of_squares)
    
    def calculate_expanded_uncertainty(self, coverage_factor=2):
        """计算扩展不确定度
        
        Args:
            coverage_factor (float): 包含因子，默认为2（约95%置信区间）
        
        Returns:
            tuple: (扩展不确定度, 置信区间百分比)
        """
        combined_uncertainty = self.calculate_combined_uncertainty()
        expanded_uncertainty = combined_uncertainty * coverage_factor
        
        # 根据包含因子估算置信区间
        coverage_percentage = self._estimate_coverage(coverage_factor)
        
        return expanded_uncertainty, coverage_percentage
    
    def _estimate_coverage(self, coverage_factor):
        """根据包含因子估算置信区间百分比
        
        Args:
            coverage_factor (float): 包含因子
        
        Returns:
            float: 置信区间百分比
        """
        # 这是基于正态分布的近似值
        if coverage_factor == 1:
            return 68.27
        elif coverage_factor == 1.645:
            return 90
        elif coverage_factor == 1.96:
            return 95
        elif coverage_factor == 2:
            return 95.45
        elif coverage_factor == 2.576:
            return 99
        elif coverage_factor == 3:
            return 99.73
        else:
            # 简单线性插值
            if coverage_factor < 1:
                return coverage_factor * 68.27
            elif coverage_factor < 2:
                return 68.27 + (coverage_factor - 1) * (95.45 - 68.27)
            elif coverage_factor < 3:
                return 95.45 + (coverage_factor - 2) * (99.73 - 95.45)
            else:
                return 99.73 + (coverage_factor - 3) * 0.27
    
    def calculate_relative_uncertainty(self):
        """计算相对不确定度
        
        Returns:
            float: 相对不确定度（百分比）
        """
        result = self.calculate_result()
        combined_uncertainty = self.calculate_combined_uncertainty()
        
        if result == 0:
            raise ValueError("结果为零，无法计算相对不确定度")
        
        return (combined_uncertainty / abs(result)) * 100
    
    def get_sensitivity_coefficients(self):
        """计算灵敏度系数
        
        Returns:
            dict: 各变量的灵敏度系数
        """
        if not self.model_manager.model:
            raise ValueError("模型未设置")
        
        coefficients = {}
        epsilon = 1e-8  # 微小增量
        
        # 计算基准值
        base_result = self.calculate_result()
        
        for var_name, (value, uncertainty) in self.model_manager.variables.items():
            # 创建变量副本并添加微小增量
            temp_variables = self.model_manager.variables.copy()
            temp_variables[var_name] = (value + epsilon, uncertainty)
            
            # 临时模型管理器
            from .model import ModelManager
            temp_model_manager = ModelManager()
            temp_model_manager.model = self.model_manager.model
            temp_model_manager.variables = temp_variables
            
            # 创建临时计算器
            temp_calculator = UncertaintyCalculator(temp_model_manager)
            
            try:
                # 计算扰动后的结果
                perturbed_result = temp_calculator.calculate_result()
                # 计算灵敏度系数（偏导数近似）
                coefficients[var_name] = (perturbed_result - base_result) / epsilon
            except Exception as e:
                raise ValueError(f"计算变量 {var_name} 的灵敏度系数失败: {str(e)}")
        
        return coefficients
    
    def get_uncertainty_budget(self):
        """获取完整的不确定度预算
        
        Returns:
            dict: 包含各分量、灵敏度系数、贡献等信息
        """
        components = self.calculate_components()
        coefficients = self.get_sensitivity_coefficients()
        combined_uncertainty = self.calculate_combined_uncertainty()
        
        budget = {}
        for var_name in components:
            component = components[var_name]
            coefficient = coefficients.get(var_name, 0)
            contribution = (component / combined_uncertainty) ** 2 * 100 if combined_uncertainty > 0 else 0
            
            budget[var_name] = {
                'component': component,
                'coefficient': coefficient,
                'contribution_percent': contribution
            }
        
        return budget