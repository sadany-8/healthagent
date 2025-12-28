from functools import wraps
from utils.logging import logger
import traceback

ERROR_STORE = []

def trace(layer_name: str):
    def decorator(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            try:
                logger.debug(f"[{layer_name}] Enter: {func.__name__}")
                return await func(*args, **kwargs)
            except Exception as e:
                tb = traceback.format_exc()
                logger.error(f"❌ Error in [{layer_name}] {func.__name__}: {e}")
                logger.error(tb)
                ERROR_STORE.append({
                    "layer": layer_name,
                    "function": func.__name__,
                    "error": str(e),
                    "traceback": tb
                })
                raise e

        def sync_wrapper(*args, **kwargs):
            try:
                logger.debug(f"[{layer_name}] Enter: {func.__name__}")
                return func(*args, **kwargs)
            except Exception as e:
                tb = traceback.format_exc()
                logger.error(f"❌ Error in [{layer_name}] {func.__name__}: {e}")
                logger.error(tb)
                ERROR_STORE.append({
                    "layer": layer_name,
                    "function": func.__name__,
                    "error": str(e),
                    "traceback": tb
                })
                raise e

        # Detect if function is async
        if callable(getattr(func, "__await__", None)):
            return async_wrapper
        return sync_wrapper

    return decorator
