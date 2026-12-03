import pytest

from app.services.task_service import validate_title


def test_empty_title():
    with pytest.raises(ValueError):
        validate_title("")


import pytest

from app.services.task_service import validate_title


def test_empty_title():
    with pytest.raises(ValueError):
        validate_title("")


def test_blank_title():
    with pytest.raises(ValueError):
        validate_title("   ")