"""
为整个工程提供路径工具类
"""
import os
def get_project_root() -> str:
    """
    获取工具所在项目根目录
    :return:
    """
    current_file = os.path.abspath(__file__)
    current_dir = os.path.dirname(current_file)
    project_root = os.path.dirname(current_dir)
    return project_root

def get_abs_path(relative_path: str) -> str:
    """
    获取绝对路径
    :param relative_path: 相对路径
    :return: 绝对路径
    """
    project_root = get_project_root()
    return os.path.join(project_root, relative_path)

if __name__ == "__main__":
    
    print(get_abs_path("utils/path_tool.py"))
