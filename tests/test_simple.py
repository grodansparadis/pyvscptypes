# the inclusion of the tests module is not meant to offer best practices for
# testing in general, but rather to support the `find_packages` example in
# setup.py that excludes installing the "tests" package

import importlib.util
import os

# The module file is named vscp-type.py, which is not a valid name for a
# normal import statement, so load it from its path.
_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'vscp-type.py')
_spec = importlib.util.spec_from_file_location('vscp_type', _path)
vscp_type = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vscp_type)


def test_success():
    assert vscp_type.VSCP_TYPE_PROTOCOL_ACTIVATE_NEW_IMAGE_ACK == 48
    assert vscp_type.VSCP_TYPE_MEASUREMENT_TEMPERATURE == 6


def test_alternative_tokens():
    # Old misspelled tokens are kept with the same value as the corrected ones
    assert vscp_type.VSCP_TYPE_MEASUREMENT_DOSE_EQUIVALENT == 61
    assert vscp_type.VSCP_TYPE_MEASUREMENT_DOSE_EQVIVALENT == vscp_type.VSCP_TYPE_MEASUREMENT_DOSE_EQUIVALENT


if __name__ == "__main__":
    test_success()
    test_alternative_tokens()
    print("Everything passed")
