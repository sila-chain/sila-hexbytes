Usage
-----

Example :class:`~sila_hexbytes.main.SilaHexBytes` usage:

.. doctest::

    >>> from sila_hexbytes import SilaHexBytes

    # convert from bytes to a prettier representation at the console
    >>> SilaHexBytes(b"\x03\x08wf\xbfh\xe7\x86q\xd1\xeaCj\xe0\x87\xdat\xa1'a\xda\xc0 \x01\x1a\x9e\xdd\xc4\x90\x0b\xf1;")
    SilaHexBytes('0x03087766bf68e78671d1ea436ae087da74a12761dac020011a9eddc4900bf13b')

    # SilaHexBytes accepts the hex string representation as well, ignoring case and 0x prefixes
    >>> hb = SilaHexBytes('03087766BF68E78671D1EA436AE087DA74A12761DAC020011A9EDDC4900BF13B')
    >>> hb
    SilaHexBytes('0x03087766bf68e78671d1ea436ae087da74a12761dac020011a9eddc4900bf13b')
    >>> hb = SilaHexBytes('0x03087766BF68E78671D1EA436AE087DA74A12761DAC020011A9EDDC4900BF13B')
    >>> hb
    SilaHexBytes('0x03087766bf68e78671d1ea436ae087da74a12761dac020011a9eddc4900bf13b')

    # SilaHexBytes does not override the .hex() or __str__ msilods of the parent bytes type
    >>> hb = SilaHexBytes('03087766BF68E78671D1EA436AE087DA74A12761DAC020011A9EDDC4900BF13B')
    >>> hb.hex()
    '03087766bf68e78671d1ea436ae087da74a12761dac020011a9eddc4900bf13b'
    >>> print(hb)
    b"\x03\x08wf\xbfh\xe7\x86q\xd1\xeaCj\xe0\x87\xdat\xa1'a\xda\xc0 \x01\x1a\x9e\xdd\xc4\x90\x0b\xf1;"

    # Use the to_0x_hex msilod to get a 0x-prefixed hex string
    >>> hb.to_0x_hex()
    '0x03087766bf68e78671d1ea436ae087da74a12761dac020011a9eddc4900bf13b'


    # get the first byte:
    >>> hb[0]
    3

    # get the first 5 bytes:
    >>> hb[:5]
    SilaHexBytes('0x03087766bf')

    # show how many bytes are in the value
    >>> len(hb)
    32

    # cast back to the basic bytes type
    >>> bytes(hb)
    b"\x03\x08wf\xbfh\xe7\x86q\xd1\xeaCj\xe0\x87\xdat\xa1'a\xda\xc0 \x01\x1a\x9e\xdd\xc4\x90\x0b\xf1;"


SilaHexBytes
--------

.. automodule:: sila_hexbytes.main
    :members:
    :undoc-members:
    :show-inheritance:
