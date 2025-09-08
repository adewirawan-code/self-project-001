import logging
from logging.handlers import RotatingFileHandler
import os

class AuditLogger:
    def __init__(self, enabled=True, log_level='INFO', log_folder='logs', max_mb=5):
        self.enabled = enabled
        self.log_level = getattr(logging, log_level.upper(), logging.INFO)
        self.log_folder = log_folder
        self.max_bytes = max_mb * 1024 * 1024
        self.log_file = os.path.join(self.log_folder, 'audit.log')
        self.logger = None
        self._setup_logger()

    def _setup_logger(self):
        if not self.enabled:
            self.logger = logging.getLogger("audit")
            self.logger.disabled = True
            return

        if not os.path.exists(self.log_folder):
            os.makedirs(self.log_folder)

        self.logger = logging.getLogger("audit")
        self.logger.setLevel(self.log_level)
        handler = RotatingFileHandler(self.log_file, maxBytes=self.max_bytes, backupCount=5)
        formatter = logging.Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s')
        handler.setFormatter(formatter)
        if not self.logger.handlers:
            self.logger.addHandler(handler)

    def log(self, level, message):
        if not self.enabled or not self.logger:
            return
        if hasattr(self.logger, level):
            getattr(self.logger, level)(message)
        else:
            self.logger.info(message)