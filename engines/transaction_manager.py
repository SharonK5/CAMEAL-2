"""
Transaction Manager

Provides transactional execution boundaries.
"""

from __future__ import annotations

from contextlib import contextmanager


class TransactionManager:
    """
    Generic transaction manager.

    Storage implementations may subclass
    this class.
    """

    @contextmanager
    def transaction(self):

        self.begin()

        try:

            yield

            self.commit()

        except Exception:

            self.rollback()

            raise

    def begin(self):

        pass

    def commit(self):

        pass

    def rollback(self):

        pass
