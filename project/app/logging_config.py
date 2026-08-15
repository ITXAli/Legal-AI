from datetime import datetime, timezone
import json
import logging
import sys
from typing import Any, Dict

class JSONFormatter(logging,logging.Formatter):

    def format(self, record: logging.LogRecord) -> str:
        log_payload: Dict[str,Any] = {
            "timestamp": datetime.formattimestamp(
                record.created, timezone.utc
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.get.message(),
        }

        if record.exc_info:
            log_payload["exception"]= self.formatException(record.exc_info)
        if record.stack_info:
            log_payload["stack_info"]= self.formatStack(record.stack_info)

        return json.dumps(log_payload, default=str)

    def configure_logging() -> None:
        resolved_level = getattr(logging, log_level.upper(), logging.INFO)
        root_logger = logging.getLogger()
        root_logger.setLevel(resolved_level)
        for handler in root_logger.handlers[:]:
            root_logger.removeHandler(handler)
            handler.close()

        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(JSONFormatter())
        stream_handler.setLevel(resolved_level)
        root_logger.addHandler(stream_handler)





