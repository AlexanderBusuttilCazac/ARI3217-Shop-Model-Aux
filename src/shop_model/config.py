import logging
import os

import yaml

logger = logging.getLogger(__name__)


def load_config(path=None):
	path = path or os.environ.get("CONFIG_PATH", "config/config.yaml")
	with open(path) as f:
		config = yaml.safe_load(f)
	logger.info("Loaded config from %s", path)
	return config


def data_path(config):
	"""The training data file. DATA_PATH in the environment overrides config.yaml."""
	return os.environ.get("DATA_PATH", config["data_path"])