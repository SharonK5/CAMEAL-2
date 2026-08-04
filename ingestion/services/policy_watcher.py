"""
Policy Watcher Service

Monitors policy configuration changes and
requests policy reloads.

Responsibilities:
- filesystem monitoring
- change detection
- reload callback triggering

Does NOT:
- validate policies
- interpret policies
- enforce policies
- modify registries directly
"""

from __future__ import annotations

from pathlib import Path
from threading import Event
from typing import Callable, Optional

from watchdog.observers import Observer
from watchdog.events import (
    FileSystemEventHandler,
)


class PolicyChangeHandler(
    FileSystemEventHandler
):

    def __init__(
        self,
        callback: Callable[[], None],
    ):
        self.callback = callback


    def on_modified(
        self,
        event,
    ):

        if event.is_directory:
            return

        if event.src_path.endswith(
            (".yaml", ".yml")
        ):
            self.callback()



    def on_created(
        self,
        event,
    ):

        if event.is_directory:
            return

        if event.src_path.endswith(
            (".yaml", ".yml")
        ):
            self.callback()



class PolicyWatcher:

    """
    Watches policy directories.

    Example:

        watcher = PolicyWatcher(
            path="ingestion/policies",
            reload_callback=reload_policies
        )

        watcher.start()

    """


    def __init__(
        self,
        path: Path,
        reload_callback: Callable[[], None],
    ):

        self.path = Path(path)

        self.reload_callback = reload_callback

        self.observer: Optional[Observer] = None

        self.stop_event = Event()



    def start(self):

        if self.observer:
            return


        handler = PolicyChangeHandler(
            self.reload_callback
        )


        self.observer = Observer()


        self.observer.schedule(
            handler,
            str(self.path),
            recursive=True,
        )


        self.observer.start()



    def stop(self):

        if not self.observer:
            return


        self.observer.stop()

        self.observer.join()

        self.observer = None



    def running(self) -> bool:

        return (
            self.observer is not None
        )
