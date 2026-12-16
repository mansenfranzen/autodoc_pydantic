from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar('T')


class Page(BaseModel, Generic[T]):
    entry: T
    """The entry on this page."""


class IntPage(Page[int]):
    pass
