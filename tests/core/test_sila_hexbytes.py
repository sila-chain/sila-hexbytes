import pickle

import pytest
from sil_utils import (
    decode_hex,
    remove_0x_prefix,
)
from sil_utils import (
    to_bytes as standard_to_bytes,
)
from hypothesis import (
    given,
)
from hypothesis import (
    strategies as st,
)

from sila_hexbytes import (
    SilaHexBytes,
)

hexstr_strategy = st.from_regex(r"\A(0[xX])?[0-9a-fA-F]*\Z")


def assert_equal(sila_hexbytes, bytes_expected):
    assert sila_hexbytes == bytes_expected
    assert len(sila_hexbytes) == len(bytes_expected)
    for byte_actual, byte_expected in zip(sila_hexbytes, bytes_expected, strict=True):
        assert byte_actual == byte_expected
    assert bytes(sila_hexbytes) == bytes_expected


@given(st.binary())
def test_bytes_inputs(primitive):
    wrapped = SilaHexBytes(primitive)
    assert_equal(wrapped, primitive)


@given(st.binary())
def test_bytearray_inputs(primitive):
    byte_array_input = bytearray(primitive)
    wrapped = SilaHexBytes(byte_array_input)
    assert_equal(wrapped, primitive)


@given(st.binary())
def test_memoryview_inputs(primitive):
    memoryview_input = memoryview(primitive)
    wrapped = SilaHexBytes(memoryview_input)
    assert_equal(wrapped, primitive)


@pytest.mark.parametrize(
    "boolval, expected_repr",
    (
        (True, "SilaHexBytes('0x01')"),
        (False, "SilaHexBytes('0x00')"),
    ),
)
def test_bool_inputs(boolval, expected_repr):
    wrapped = SilaHexBytes(boolval)
    assert repr(wrapped) == expected_repr
    assert_equal(wrapped, standard_to_bytes(boolval))


@given(st.integers(max_value=-1))
def test_invalid_integer_inputs(integer):
    with pytest.raises(ValueError) as exc_info:
        SilaHexBytes(integer)

    message = str(exc_info.value)
    assert "negative" in message
    assert str(integer) in message


@given(st.integers(min_value=0))
def test_integer_inputs(integer):
    wrapped = SilaHexBytes(integer)
    assert hex(integer)[2:] in repr(wrapped)
    assert_equal(wrapped, standard_to_bytes(integer))


@given(hexstr_strategy)
def test_hex_inputs(hex_input):
    wrapped = SilaHexBytes(hex_input)
    if len(hex_input) % 2 == 0:
        even_hex_input = hex_input
    else:
        even_hex_input = "0" + remove_0x_prefix(hex_input)
    expected = decode_hex(even_hex_input)
    assert_equal(wrapped, expected)


def test_pretty_output():
    hb = SilaHexBytes(b"\x0f\x1a")
    assert repr(hb) == "SilaHexBytes('0x0f1a')"


def test_does_not_break_bytes_hex():
    hb = SilaHexBytes(b"\x0f\x1a")
    assert hb.hex() == "0f1a"


def test_to_0x_hex():
    hb = SilaHexBytes(b"\x0f\x1a")
    assert hb.to_0x_hex() == "0x0f1a"


@given(st.binary(), st.integers())
def test_sila_hexbytes_index(primitive, index):
    sila_hexbytes = SilaHexBytes(primitive)
    if index >= len(primitive) or index < -1 * len(primitive):
        with pytest.raises(IndexError):
            sila_hexbytes[index]
    else:
        assert sila_hexbytes[index] == primitive[index]


@given(st.binary(), st.integers(), st.integers())
def test_slice(primitive, start, stop):
    sila_hexbytes = SilaHexBytes(primitive)
    expected = SilaHexBytes(primitive[start:stop])
    assert sila_hexbytes[start:stop] == expected


@given(st.binary(), st.integers(), st.integers(), st.integers())
def test_slice_stepped(primitive, start, stop, step):
    sila_hexbytes = SilaHexBytes(primitive)
    if step == 0:
        step = None
    expected = SilaHexBytes(primitive[start:stop:step])
    assert sila_hexbytes[start:stop:step] == expected


def test_reduce_consistency():
    obj = SilaHexBytes(b"0x1234")

    reduce_fn, reduce_args, *maybe_state = obj.__reduce__()

    # recreate manually using reduce_fn
    recreated = reduce_fn(*reduce_args)
    if maybe_state:
        recreated.__setstate__(maybe_state[0])

    # check recreated instance equals original
    assert recreated == obj  # or compare fields manually

    dumped = pickle.dumps(obj)
    loaded = pickle.loads(dumped)

    assert loaded == obj
