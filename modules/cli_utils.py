# -*- coding: utf-8 -*-

from colorama import init, Fore, Style

# 初始化colorama
init(autoreset=True)

def print_header(text):
    """打印带边框的标题
    
    Args:
        text (str): 标题文本
    """
    border = "=" * (len(text) + 4)
    print(f"\n{Fore.BLUE}{border}")
    print(f"{Fore.BLUE}| {Fore.WHITE}{Style.BRIGHT}{text}{Style.RESET_ALL}{Fore.BLUE} |")
    print(f"{Fore.BLUE}{border}{Style.RESET_ALL}")

def print_separator():
    """打印分隔线"""
    print(f"{Fore.CYAN}{'-' * 60}{Style.RESET_ALL}")

def print_success(message):
    """打印成功消息
    
    Args:
        message (str): 消息文本
    """
    print(f"{Fore.GREEN}{Style.BRIGHT}✓ {message}{Style.RESET_ALL}")

def print_error(message):
    """打印错误消息
    
    Args:
        message (str): 消息文本
    """
    print(f"{Fore.RED}{Style.BRIGHT}✗ {message}{Style.RESET_ALL}")

def print_warning(message):
    """打印警告消息
    
    Args:
        message (str): 消息文本
    """
    print(f"{Fore.YELLOW}{Style.BRIGHT}⚠ {message}{Style.RESET_ALL}")

def print_info(message):
    """打印信息消息
    
    Args:
        message (str): 消息文本
    """
    print(f"{Fore.CYAN}{Style.BRIGHT}ℹ {message}{Style.RESET_ALL}")

def print_table(data, headers):
    """打印表格
    
    Args:
        data (list): 数据行列表
        headers (list): 表头列表
    """
    if not data:
        print_info("暂无数据")
        return
    
    # 计算每列的最大宽度
    column_widths = [len(header) for header in headers]
    
    for row in data:
        for i, cell in enumerate(row):
            cell_str = str(cell)
            if len(cell_str) > column_widths[i]:
                column_widths[i] = len(cell_str)
    
    # 打印表头
    header_line = "│"
    for i, header in enumerate(headers):
        header_line += f" {header:^{column_widths[i]}} │"
    
    separator = "├"
    for width in column_widths:
        separator += "─" * (width + 2) + "┼"
    separator = separator[:-1] + "┤"
    
    top_border = "┌"
    for width in column_widths:
        top_border += "─" * (width + 2) + "┬"
    top_border = top_border[:-1] + "┐"
    
    bottom_border = "└"
    for width in column_widths:
        bottom_border += "─" * (width + 2) + "┴"
    bottom_border = bottom_border[:-1] + "┘"
    
    print(f"{Fore.CYAN}{top_border}")
    print(f"{Fore.CYAN}{header_line}")
    print(f"{Fore.CYAN}{separator}")
    
    # 打印数据行
    for row in data:
        row_line = "│"
        for i, cell in enumerate(row):
            row_line += f" {str(cell):^{column_widths[i]}} │"
        print(f"{Fore.WHITE}{row_line}")
    
    print(f"{Fore.CYAN}{bottom_border}{Style.RESET_ALL}")

def print_menu(options):
    """打印菜单
    
    Args:
        options (list): 菜单项列表
    """
    print(f"\n{Fore.MAGENTA}{Style.BRIGHT}请选择操作:{Style.RESET_ALL}")
    for i, option in enumerate(options, 1):
        print(f"  {Fore.YELLOW}{i}.{Style.RESET_ALL} {option}")

def get_input(prompt, default=None, required=False):
    """获取用户输入
    
    Args:
        prompt (str): 提示文本
        default (any): 默认值
        required (bool): 是否必填
    
    Returns:
        str: 用户输入
    """
    while True:
        if default is not None:
            prompt_text = f"{Fore.CYAN}{prompt} (默认: {default}): {Style.RESET_ALL}"
        else:
            prompt_text = f"{Fore.CYAN}{prompt}: {Style.RESET_ALL}"
        
        user_input = input(prompt_text).strip()
        
        if not user_input:
            if default is not None:
                return default
            elif required:
                print_error("此项为必填，请重新输入")
                continue
            else:
                return ""
        
        return user_input

def get_numeric_input(prompt, default=None, required=False, min_value=None, max_value=None):
    """获取数值输入
    
    Args:
        prompt (str): 提示文本
        default (float): 默认值
        required (bool): 是否必填
        min_value (float): 最小值
        max_value (float): 最大值
    
    Returns:
        float: 用户输入的数值
    """
    while True:
        user_input = get_input(prompt, default, required)
        
        if not user_input:
            if required:
                print_error("此项为必填，请重新输入")
                continue
            else:
                return None
        
        try:
            value = float(user_input)
            
            if min_value is not None and value < min_value:
                print_error(f"值必须大于等于 {min_value}")
                continue
            
            if max_value is not None and value > max_value:
                print_error(f"值必须小于等于 {max_value}")
                continue
            
            return value
            
        except ValueError:
            print_error("请输入有效的数字")
            continue

def print_progress(current, total, bar_length=50):
    """打印进度条
    
    Args:
        current (int): 当前进度
        total (int): 总进度
        bar_length (int): 进度条长度
    """
    percent = current / total
    filled_length = int(bar_length * current // total)
    bar = '█' * filled_length + '-' * (bar_length - filled_length)
    
    print(f"\r{Fore.GREEN}[{bar}] {Fore.YELLOW}{percent:.1%}{Style.RESET_ALL}", end='')
    
    if current == total:
        print()

def print_banner():
    """打印程序横幅"""
    banner = f"""
{Fore.BLUE}{Style.BRIGHT}╔═══════════════════════════════════════════════╗
║                   不确定度分析工具                 ║
║             Uncertainty Analysis Tool           ║
║                                               ║
║     基于 uncertainties 库开发的专业不确定度分析工具   ║
╚═══════════════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)