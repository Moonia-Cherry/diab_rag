"""
配置管理模块
管理BGE前缀等系统配置
"""

import json
from pathlib import Path
from typing import Dict, Any, Optional


class ConfigManager:
    """配置文件管理器"""

    DEFAULT_CONFIG = {
        "model_name": "BAAI/bge-base-zh",
        "use_bge_prefix": True,
        "index_type": "flat",
        "embedding_dim": 768,
        "version": "1.0"
    }

    def __init__(self, config_path: str = "config.json"):
        """
        初始化配置管理器

        Args:
            config_path: 配置文件路径
        """
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                print(f"✓ 配置文件已加载: {self.config_path}")
                return config
            except Exception as e:
                print(f"⚠ 加载配置文件失败: {e}，使用默认配置")
                return self.DEFAULT_CONFIG.copy()
        else:
            print(f"⚠ 配置文件不存在: {self.config_path}，使用默认配置")
            return self.DEFAULT_CONFIG.copy()

    def save(self) -> None:
        """保存配置到文件"""
        try:
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            print(f"✓ 配置已保存: {self.config_path}")
        except Exception as e:
            print(f"✗ 保存配置失败: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值

        Args:
            key: 配置键
            default: 默认值

        Returns:
            配置值
        """
        return self.config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """
        设置配置值

        Args:
            key: 配置键
            value: 配置值
        """
        self.config[key] = value

    def update(self, data: Dict[str, Any]) -> None:
        """
        批量更新配置

        Args:
            data: 配置字典
        """
        self.config.update(data)

    def __repr__(self) -> str:
        return json.dumps(self.config, indent=2, ensure_ascii=False)

    def print_config(self) -> None:
        """打印当前配置"""
        print("\n=== 当前配置 ===")
        for key, value in self.config.items():
            print(f"  {key}: {value}")
        print("=" * 40)


# 全局配置实例
_global_config: Optional[ConfigManager] = None


def get_config() -> ConfigManager:
    """获取全局配置实例"""
    global _global_config
    if _global_config is None:
        _global_config = ConfigManager()
    return _global_config


def reset_config() -> None:
    """重置全局配置实例"""
    global _global_config
    _global_config = None
