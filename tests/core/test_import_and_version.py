def test_import_and_version():
    import sila_hexbytes

    assert isinstance(sila_hexbytes.__version__, str)
