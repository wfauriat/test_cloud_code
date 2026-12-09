"""Non-blocking Qt background worker utilities for solver and UQ tasks."""

from __future__ import annotations

import os
import traceback
from collections.abc import Callable
from typing import Any

from PySide6.QtCore import QObject, QRunnable, QThreadPool, Signal, Slot


class WorkerSignals(QObject):
    """Signals emitted by a ``FunctionWorker``."""

    started = Signal(str)
    progress = Signal(int, str)  # (percent 0..100, message)
    result = Signal(object)
    error = Signal(str)
    finished = Signal()


class FunctionWorker(QRunnable):
    """Run an arbitrary Python callable in a Qt thread pool without blocking the UI."""

    def __init__(
        self,
        fn: Callable[..., Any],
        *args: Any,
        name: str = "task",
        pass_progress: bool = False,
        **kwargs: Any,
    ) -> None:
        super().__init__()
        self.fn = fn
        self.args = args
        self.kwargs = kwargs
        self.name = name
        self.pass_progress = pass_progress
        self.signals = WorkerSignals()
        self._cancelled = False

    def cancel(self) -> None:
        self._cancelled = True

    @property
    def is_cancelled(self) -> bool:
        return self._cancelled

    @Slot()
    def run(self) -> None:
        # Keep BLAS single-threaded inside worker threads to avoid oversubscription
        os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
        os.environ.setdefault("OMP_NUM_THREADS", "1")
        self.signals.started.emit(self.name)
        try:
            if self.pass_progress:
                out = self.fn(
                    *self.args,
                    progress_cb=self.signals.progress.emit,
                    cancel_check=lambda: self._cancelled,
                    **self.kwargs,
                )
            else:
                out = self.fn(*self.args, **self.kwargs)
        except Exception:
            self.signals.error.emit(traceback.format_exc())
        else:
            if not self._cancelled:
                self.signals.result.emit(out)
        finally:
            self.signals.finished.emit()


class TaskManager:
    """Thin wrapper around ``QThreadPool.globalInstance()`` keeping references alive."""

    def __init__(self, max_threads: int | None = None) -> None:
        self.pool = QThreadPool.globalInstance()
        if max_threads is not None:
            self.pool.setMaxThreadCount(max_threads)
        self._active: list[FunctionWorker] = []

    def submit(
        self,
        fn: Callable[..., Any],
        *args: Any,
        name: str = "task",
        pass_progress: bool = False,
        on_result: Callable[[Any], None] | None = None,
        on_error: Callable[[str], None] | None = None,
        on_progress: Callable[[int, str], None] | None = None,
        on_finished: Callable[[], None] | None = None,
        **kwargs: Any,
    ) -> FunctionWorker:
        worker = FunctionWorker(fn, *args, name=name, pass_progress=pass_progress, **kwargs)
        self._active.append(worker)

        if on_result is not None:
            worker.signals.result.connect(on_result)
        if on_error is not None:
            worker.signals.error.connect(on_error)
        if on_progress is not None:
            worker.signals.progress.connect(on_progress)

        def _cleanup() -> None:
            if worker in self._active:
                self._active.remove(worker)
            if on_finished is not None:
                on_finished()

        worker.signals.finished.connect(_cleanup)
        self.pool.start(worker)
        return worker

    def cancel_all(self) -> None:
        for w in list(self._active):
            w.cancel()

    def wait_for_done(self, msecs: int = 30000) -> bool:
        return self.pool.waitForDone(msecs)
