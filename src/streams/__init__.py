try:
    # attempt to import class 'recursion' from the implementation module
    # 'type: ignore' avoids VSCode marking if module is not present
    from .stream_impl import Stream # type: ignore

except ImportError:
    # no implementation module is present, import from the default module
    from .stream import Stream

# import 'main()' function from 'driver.py'
from .driver import main


# restrict exports including non-underscored names
__all__ = ["Stream"]
