# This module sets up and manages an asyncio event loop running in a separate thread.
# It provides a helper class, AsyncioLoop, to run coroutines in the background thread.
# The event loop can be accessed or used to run coroutines via the methods in AsyncioLoop.


import asyncio
from threading import Thread

_loop = asyncio.new_event_loop()

def _run_asyncio_loop():
    asyncio.set_event_loop(_loop)
    _loop.run_forever()

_thread = Thread(target=_run_asyncio_loop)
_thread.start()

class AsyncioLoop:
    """
    A helper class for running an asyncio event loop in a separate thread.
    """
    def run(self, coro):
        """
        Runs a coroutine coro in the asyncio loop managed by this module.

        Parameters:
        coro (coroutine): The coroutine to be ran
        """
        asyncio.run_coroutine_threadsafe(coro, _loop)

    def instance(self):
        """
        Return the running event loop in the thread managed by this module.

        Returns:
        (event loop): The event loop managed by this module
        """
        return _loop
