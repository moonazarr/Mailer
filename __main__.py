import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import Mailer
import json

config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config', 'config.json')
with open(config_path, 'r') as cfg:
    CONFIG = json.load(cfg)

Mailer(**CONFIG)
