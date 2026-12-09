import logging

from app.core.logging import configure_logging


def test_configure_logging_writes_a_file(tmp_path):
    root = logging.getLogger()
    saved_handlers = list(root.handlers)
    saved_level = root.level
    log_path = tmp_path / "kira.log"

    try:
        configure_logging(file_path=str(log_path))
        logging.getLogger("test.file").info("hello from the file handler")
        for handler in root.handlers:
            handler.flush()
        content = log_path.read_text(encoding="utf-8")
    finally:
        for handler in list(root.handlers):
            if getattr(handler, "_kira_managed", False):
                handler.close()
        root.handlers[:] = saved_handlers
        root.setLevel(saved_level)

    assert "hello from the file handler" in content
    assert "INFO" in content
