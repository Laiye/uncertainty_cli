#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import click
from colorama import init, Fore, Style
from modules.model import ModelManager
from modules.uncertainty import UncertaintyCalculator
from modules.cli_utils import print_header, print_separator, print_error, print_success

# 初始化colorama
init(autoreset=True)

@click.group()
@click.version_option(version='1.0.0')
def cli():
    """不确定度分析CLI程序
    
    基于uncertainties库开发的不确定度分析工具，支持数学模型设置、
    标准不确定度分析、不确定度分量计算、合成标准不确定度和扩展不确定度计算。
    """
    pass

@cli.command()
@click.option('--model', '-m', type=str, help='数学模型表达式')
def set_model(model):
    """设置数学模型"""
    model_manager = ModelManager()
    if model:
        try:
            model_manager.set_model(model)
            print_success(f"数学模型已设置: {model}")
        except Exception as e:
            print_error(f"设置模型失败: {str(e)}")
    else:
        print_error("请提供数学模型表达式")

@cli.command()
@click.option('--variable', '-v', type=str, help='变量名')
@click.option('--value', '-val', type=float, help='变量值')
@click.option('--uncertainty', '-u', type=float, help='标准不确定度')
def add_variable(variable, value, uncertainty):
    """添加变量及其不确定度"""
    model_manager = ModelManager()
    try:
        model_manager.add_variable(variable, value, uncertainty)
        print_success(f"变量 {variable} = {value} ± {uncertainty} 已添加")
    except Exception as e:
        print_error(f"添加变量失败: {str(e)}")

@cli.command()
def analyze():
    """分析不确定度"""
    model_manager = ModelManager()
    calculator = UncertaintyCalculator(model_manager)
    
    if not model_manager.model:
        print_error("请先设置数学模型")
        return
    
    if not model_manager.variables:
        print_error("请先添加变量")
        return
    
    print_header("不确定度分析结果")
    
    # 显示模型和变量
    print(f"\n{Fore.CYAN}数学模型: {Style.BRIGHT}{model_manager.model}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}变量信息:{Style.RESET_ALL}")
    for var, (value, uncertainty) in model_manager.variables.items():
        print(f"  {var} = {value} ± {uncertainty}")
    
    # 计算不确定度分量
    components = calculator.calculate_components()
    print(f"\n{Fore.YELLOW}不确定度分量:{Style.RESET_ALL}")
    for var, component in components.items():
        print(f"  {var}: {component:.4f}")
    
    # 计算合成标准不确定度
    combined = calculator.calculate_combined_uncertainty()
    print(f"\n{Fore.GREEN}合成标准不确定度: {combined:.4f}{Style.RESET_ALL}")
    
    # 计算扩展不确定度
    expanded, coverage = calculator.calculate_expanded_uncertainty()
    print(f"{Fore.GREEN}扩展不确定度 ({coverage}% 置信区间): {expanded:.4f}{Style.RESET_ALL}")
    
    # 显示最终结果
    result = calculator.calculate_result()
    print(f"\n{Fore.MAGENTA}最终结果: {result:.4f} ± {expanded:.4f} ({coverage}% 置信区间){Style.RESET_ALL}")

@cli.command()
def show():
    """显示当前模型和变量"""
    model_manager = ModelManager()
    print_header("当前配置")
    
    if model_manager.model:
        print(f"{Fore.CYAN}数学模型: {Style.BRIGHT}{model_manager.model}{Style.RESET_ALL}")
    else:
        print(f"{Fore.YELLOW}尚未设置数学模型{Style.RESET_ALL}")
    
    if model_manager.variables:
        print(f"\n{Fore.CYAN}变量列表:{Style.RESET_ALL}")
        for var, (value, uncertainty) in model_manager.variables.items():
            print(f"  {var} = {value} ± {uncertainty}")
    else:
        print(f"{Fore.YELLOW}尚未添加变量{Style.RESET_ALL}")

@cli.command()
def clear():
    """清除所有配置"""
    model_manager = ModelManager()
    model_manager.clear()
    print_success("所有配置已清除")

if __name__ == '__main__':
    cli()