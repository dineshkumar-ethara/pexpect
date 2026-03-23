"""Implementation of coroutines without using ``async def``/``await`` keywords.

``@asyncio.coroutine`` and ``yield from`` are  used here instead.
"""
import asyncio
import errno
import signal
from pexpect import EOF

@asyncio.coroutine
def expect_async(expecter, timeout=None):
    pass

@asyncio.coroutine
def repl_run_command_async(repl, cmdlines, timeout=-1):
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