# Licensed under a 3-clause BSD style license - see LICENSE.rst

from collections.abc import Mapping
from typing import Final, Literal, LiteralString, Union, overload

import numpy as np
import pytest
from numpy.typing import DTypeLike, NDArray

from erfa import ufunc
from erfa._typing import Array0D, Array1D, Array2D

type DTypes = (
    Literal[
        "ufunc.EraASTROMDType",
        "ufunc.LeapSecondDType",
        "ufunc.PVDType",
        "ufunc.PVDPVDType",
        "ufunc.SignDType",
    ]
    | type[np.bytes_ | np.float64 | np.intc]
)
type RecordTypes = Literal["ufunc.PVRecord"]

DTYPES: Final[Mapping[DTypes | RecordTypes, DTypeLike]] = {
    "ufunc.EraASTROMDType": ufunc.dt_eraASTROM,
    "ufunc.LeapSecondDType": ufunc.dt_eraLEAPSECOND,
    "ufunc.PVDType": ufunc.dt_pv,
    "ufunc.PVRecord": ufunc.dt_pv,
    "ufunc.PVDPVDType": ufunc.dt_pvdpv,
    "ufunc.SignDType": ufunc.dt_sign,
    np.bytes_: "S1",
    np.float64: np.float64,
    np.intc: np.intc,
}


def _assert_array_type(arr: np.ndarray, ndim: int | None, dtype: DTypeLike) -> None:
    __tracebackhide__ = True
    if type(arr) is not np.ndarray:
        pytest.fail(f"received an instance of {type(arr)}, expected an np.ndarray")
    if ndim is not None and arr.ndim != ndim:
        pytest.fail(f"{arr.ndim = }, expected {ndim}")
    if arr.dtype != dtype:
        pytest.fail(f"{arr.dtype = }, expected {dtype}")


@overload
def assert_0d_array(
    arr: Array0D["ufunc.LeapSecondDType"], dtype: Literal["ufunc.LeapSecondDType"]
) -> None: ...
@overload
def assert_0d_array(
    arr: Array0D["ufunc.PVDType"], dtype: Literal["ufunc.PVDType"]
) -> None: ...
@overload
def assert_0d_array(
    arr: Array0D["ufunc.PVDPVDType"], dtype: Literal["ufunc.PVDPVDType"]
) -> None: ...
@overload
def assert_0d_array(
    arr: Array0D["ufunc.SignDType"], dtype: Literal["ufunc.SignDType"]
) -> None: ...
@overload
def assert_0d_array(arr: Array0D[np.bytes_], dtype: type[np.bytes_]) -> None: ...
@overload
def assert_0d_array(arr: Array0D[np.float64], dtype: type[np.float64]) -> None: ...
@overload
def assert_0d_array(arr: Array0D[np.intc], dtype: type[np.intc]) -> None: ...
def assert_0d_array(
    arr: Array0D["ufunc.LeapSecondDType"]
    | Array0D["ufunc.PVDType"]
    | Array0D["ufunc.PVDPVDType"]
    | Array0D["ufunc.SignDType"]
    | Array0D[np.bytes_]
    | Array0D[np.float64]
    | Array0D[np.intc],
    dtype: DTypes,
) -> None:
    __tracebackhide__ = True
    _assert_array_type(arr, 0, DTYPES[dtype])


@overload
def assert_1d_array(
    arr: Array1D["ufunc.LeapSecondDType"], dtype: Literal["ufunc.LeapSecondDType"]
) -> None: ...
@overload
def assert_1d_array(
    arr: Array1D["ufunc.PVDType"], dtype: Literal["ufunc.PVDType"]
) -> None: ...
@overload
def assert_1d_array(
    arr: Array1D["ufunc.PVDPVDType"], dtype: Literal["ufunc.PVDPVDType"]
) -> None: ...
@overload
def assert_1d_array(
    arr: Array1D["ufunc.SignDType"], dtype: Literal["ufunc.SignDType"]
) -> None: ...
@overload
def assert_1d_array(arr: Array1D[np.bytes_], dtype: type[np.bytes_]) -> None: ...
@overload
def assert_1d_array(arr: Array1D[np.float64], dtype: type[np.float64]) -> None: ...
@overload
def assert_1d_array(arr: Array1D[np.intc], dtype: type[np.intc]) -> None: ...
def assert_1d_array(
    arr: Array1D["ufunc.LeapSecondDType"]
    | Array1D["ufunc.PVDType"]
    | Array1D["ufunc.PVDPVDType"]
    | Array1D["ufunc.SignDType"]
    | Array1D[np.bytes_]
    | Array1D[np.float64]
    | Array1D[np.intc],
    dtype: DTypes,
) -> None:
    __tracebackhide__ = True
    _assert_array_type(arr, 1, DTYPES[dtype])


@overload
def assert_2d_array(
    arr: Array2D["ufunc.LeapSecondDType"], dtype: Literal["ufunc.LeapSecondDType"]
) -> None: ...
@overload
def assert_2d_array(
    arr: Array2D["ufunc.PVDType"], dtype: Literal["ufunc.PVDType"]
) -> None: ...
@overload
def assert_2d_array(
    arr: Array2D["ufunc.PVDPVDType"], dtype: Literal["ufunc.PVDPVDType"]
) -> None: ...
@overload
def assert_2d_array(
    arr: Array2D["ufunc.SignDType"], dtype: Literal["ufunc.SignDType"]
) -> None: ...
@overload
def assert_2d_array(arr: Array2D[np.bytes_], dtype: type[np.bytes_]) -> None: ...
@overload
def assert_2d_array(arr: Array2D[np.float64], dtype: type[np.float64]) -> None: ...
@overload
def assert_2d_array(arr: Array2D[np.intc], dtype: type[np.intc]) -> None: ...
def assert_2d_array(
    arr: Array2D["ufunc.LeapSecondDType"]
    | Array2D["ufunc.PVDType"]
    | Array2D["ufunc.PVDPVDType"]
    | Array2D["ufunc.SignDType"]
    | Array2D[np.bytes_]
    | Array2D[np.float64]
    | Array2D[np.intc],
    dtype: DTypes,
) -> None:
    __tracebackhide__ = True
    _assert_array_type(arr, 2, DTYPES[dtype])


@overload
def assert_nd_array(arr: Array2D[np.float64], dtype: type[np.float64]) -> None: ...
@overload
def assert_nd_array(
    arr: NDArray["ufunc.EraASTROMDType"], dtype: Literal["ufunc.EraASTROMDType"]
) -> None: ...
@overload
def assert_nd_array(
    arr: NDArray["ufunc.PVDType"], dtype: Literal["ufunc.PVDType"]
) -> None: ...
def assert_nd_array(
    arr: NDArray["ufunc.EraASTROMDType"]
    | NDArray["ufunc.PVDType"]
    | NDArray[np.float64],
    dtype: DTypes,
) -> None:
    __tracebackhide__ = True
    _assert_array_type(arr, None, DTYPES[dtype])


@overload
def assert_scalar(
    scalar: "ufunc.LeapSecondDType", dtype: Literal["ufunc.LeapSecondDType"]
) -> None: ...
@overload
def assert_scalar(scalar: "ufunc.PVDType", dtype: Literal["ufunc.PVDType"]) -> None: ...
@overload
def assert_scalar(
    scalar: "ufunc.PVDPVDType", dtype: Literal["ufunc.PVDPVDType"]
) -> None: ...
@overload
def assert_scalar(
    scalar: "ufunc.SignDType", dtype: Literal["ufunc.SignDType"]
) -> None: ...
@overload
def assert_scalar(scalar: np.bytes_, dtype: type[np.bytes_]) -> None: ...
@overload
def assert_scalar(scalar: np.float64, dtype: type[np.float64]) -> None: ...
@overload
def assert_scalar(scalar: np.intc, dtype: type[np.intc]) -> None: ...
def assert_scalar(
    scalar: Union[
        "ufunc.LeapSecondDType",
        "ufunc.PVDType",
        "ufunc.PVDPVDType",
        "ufunc.SignDType",
        np.bytes_,
        np.float64,
        np.intc,
    ],
    dtype: DTypes,
) -> None:
    __tracebackhide__ = True
    if not isinstance(scalar, np.generic):
        pytest.fail(f"{scalar = } is not a scalar")
    if scalar.dtype != DTYPES[dtype]:
        pytest.fail(f"{scalar.dtype = }, expected {dtype}")


def assert_record(record: "ufunc.PVRecord", dtype: RecordTypes) -> None:
    __tracebackhide__ = True
    if not isinstance(record, np.record):
        pytest.fail(f"{record = } is not a record")
    if record.dtype != DTYPES[dtype]:
        pytest.fail(f"{record.dtype = }, expected {dtype}")


@overload
def assert_literal(actual: Literal[0], expected: Literal[0]) -> None: ...
@overload
def assert_literal(actual: Literal[1], expected: Literal[1]) -> None: ...
@overload
def assert_literal(actual: Literal[2], expected: Literal[2]) -> None: ...
@overload
def assert_literal(actual: Literal[3], expected: Literal[3]) -> None: ...
@overload
def assert_literal(actual: Literal[4], expected: Literal[4]) -> None: ...
@overload
def assert_literal(actual: Literal[5], expected: Literal[5]) -> None: ...
@overload
def assert_literal(actual: Literal[8], expected: Literal[8]) -> None: ...
@overload
def assert_literal(actual: Literal[17], expected: Literal[17]) -> None: ...
@overload
def assert_literal(
    actual: Literal["(),(),(),()->(),(3, 3),(3, 3),(3, 3),(3, 3),(3, 3)"],
    expected: Literal["(),(),(),()->(),(3, 3),(3, 3),(3, 3),(3, 3),(3, 3)"],
) -> None: ...
@overload
def assert_literal(
    actual: Literal["(),(3),(3),(3),(),()->(3)"],
    expected: Literal["(),(3),(3),(3),(),()->(3)"],
) -> None: ...
@overload
def assert_literal(
    actual: Literal["(3)->(3)"], expected: Literal["(3)->(3)"]
) -> None: ...
@overload
def assert_literal(
    actual: Literal["->(3, 3)"], expected: Literal["->(3, 3)"]
) -> None: ...
@overload
def assert_literal(
    actual: Literal["->(3, 3),(3)"], expected: Literal["->(3, 3),(3)"]
) -> None: ...
def assert_literal(actual: int | LiteralString, expected: int | LiteralString) -> None:
    __tracebackhide__ = True
    if actual != expected:
        pytest.fail(f"{actual} != {expected}")


def assert_none(none: None) -> None:
    __tracebackhide__ = True
    if none is not None:
        pytest.fail(f"{none!r} is not 'None'")


@overload
def assert_0d_array_is_scalar_at_runtime(
    arr: Array0D["ufunc.PVDType"], dtype: Literal["ufunc.PVDType"]
) -> None: ...
@overload
def assert_0d_array_is_scalar_at_runtime(
    arr: Array0D[np.float64], dtype: type[np.float64]
) -> None: ...
def assert_0d_array_is_scalar_at_runtime(
    arr: Array0D["ufunc.PVDType"] | Array0D[np.float64], dtype: DTypes
) -> None:
    # Ufuncs convert 0-D ndarray instances to scalars, but they might not convert
    # 0-D ndarray subclass instances. This makes it very difficult to provide
    # annotations to 0-D array arguments that exactly match runtime behavior. It is much
    # simpler to write annotations where some return types are inferred to be 0-D arrays
    # when they are scalars at runtime. Numpy makes the same simplifications in its own
    # annotations (see https://github.com/numpy/numpy/issues/33363). Numpy scalars
    # implement many of the methods and attributes arrays do, so the simpler annotations
    # might not cause big problems even in code that does use 0-D arrays, and in
    # practice such code might not be very common.
    __tracebackhide__ = True
    if not isinstance(arr, np.generic):
        pytest.fail(f"{arr = } is not a scalar at runtime")
    if arr.dtype != DTYPES[dtype]:
        pytest.fail(f"{arr.dtype = }, expected {dtype}")
