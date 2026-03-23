"""Implementation of coroutines using ``async def``/``await`` keywords.

These keywords replaced ``@asyncio.coroutine`` and ``yield from`` from
Python 3.5 onwards.
"""
import asyncio
import errno
import signal
from sys import version_info as py_version_info
from pexpect import EOF
if py_version_info >= (3, 7):
    _loop_getter = asyncio.get_running_loop
else:
    _loop_getter = asyncio.get_event_loop

async def expect_async(expecter, timeout=None):
    pass

async def repl_run_command_async(repl, cmdlines, timeout=-1):
    pass

class PatternWaiter(asyncio.Protocol):
    transport = None

    def set_expecter(self, expecter):
        pass

    def found(self, result):
        pass

    def error(self, exc):
        pass

    def connection_made(self, transport):
        pass

    def data_received(self, data):
        pass

    def eof_received(self):
        pass

    def connection_lost(self, exc):
        pass