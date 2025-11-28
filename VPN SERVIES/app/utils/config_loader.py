import os
from typing import List, Optional


def get_config_files() -> List[dict]:
    """Get all VPN configuration files from configs directory"""
    configs_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "configs")
    
    if not os.path.exists(configs_dir):
        return []
    
    config_files = []
    for filename in os.listdir(configs_dir):
        if filename.endswith((".conf", ".ovpn")):
            file_path = os.path.join(configs_dir, filename)
            config_files.append({
                "name": filename,
                "path": file_path,
                "type": "WireGuard" if filename.endswith(".conf") else "OpenVPN"
            })
    
    return config_files


def read_config_file(file_path: str) -> Optional[str]:
    """Read VPN configuration file content"""
    try:
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return f.read()
    except Exception as e:
        print(f"Error reading config file: {e}")
    return None
