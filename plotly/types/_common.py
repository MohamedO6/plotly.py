"""
Types written by hand and used across plotly's type annotations.
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime
from typing import TYPE_CHECKING, IO, Any, Protocol, TypeVar

from typing_extensions import TypeAlias

if TYPE_CHECKING:
    from collections.abc import Mapping

    from narwhals.typing import IntoDataFrame

    from ._generated import FigureDict

__all__ = [
    "AnyPropertyValue",
    "ArrayLike",
    "Color",
    "Colorscale",
    "DataFrame",
    "Datum",
    "FigureLike",
    "ImageLike",
    "SupportsToPlotlyJson",
]

Color: TypeAlias = str
"""
A CSS colour string: a hex code, a named colour, or a function such as rgb(), hsl(), hwb(), lab(), lch() or var(--name).

Invalid colours are rejected at runtime, rather than by the type checker.
"""

Colorscale: TypeAlias = str | Sequence[Color] | Sequence[Sequence[float | Color]]
"""
A way to map numbers to colours. Any one of:

- a built-in name such as "Viridis"; append _r to reverse it ("Viridis_r")
- a list of colours, spread evenly: ["red", "white", "blue"]
- a list of [position, colour] pairs with positions from 0 to 1: [[0, "red"], [0.5, "white"], [1, "blue"]]
"""

Datum: TypeAlias = str | float | datetime | None
"""
One data point: a string, a number, a datetime, or None for a gap.
"""

AnyPropertyValue: TypeAlias = Any
"""
The value of a property that is named by a string or by a keyword argument, as in fig["layout.title.text"] or fig.update(layout_title_text="Sales").

This value is unable to be checked by type checkers, but is validated at runtime.
"""

Incomplete: TypeAlias = Any
"""
Marks a type that is expected but not yet implemented.

Each use is intended to be replaced by a real type in a later change.
"""

DataFrame: TypeAlias = "IntoDataFrame"
"""
Any dataframe that narwhals can read, such as pandas, polars or pyarrow.
"""


T_co = TypeVar("T_co", covariant=True)


class ArrayLike(Protocol[T_co]):
    """
    Anything with a length and integer indexing: a list, a tuple, a numpy array or a pandas Series.

    A plain Sequence rejects numpy arrays and pandas Series in type checkers, so this protocol stands in for it without importing numpy.
    """

    def __len__(self) -> int: ...

    def __getitem__(self, index: int, /) -> T_co: ...


class ImageLike(Protocol):
    """
    A PIL image, or anything else that can be saved in PNG format.
    Plotly converts it to a data URI.
    """

    def save(
        self, fp: IO[bytes], format: str | None = None, **params: object
    ) -> None: ...


class SupportsToPlotlyJson(Protocol):
    """
    Any plotly object that can describe itself as a plain dict: a figure, a
    trace, a layout, or any other graph object.
    """

    def to_plotly_json(self) -> Mapping[str, object]: ...


FigureLike: TypeAlias = "FigureDict | SupportsToPlotlyJson"
"""
What the plotly.io functions accept for a figure: a figure dict, or any plotly
object, such as a Figure or a single trace, that has a to_plotly_json method.
"""
