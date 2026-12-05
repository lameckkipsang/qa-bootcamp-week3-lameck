import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {
                "id": 1,
                "username": "lameck",
                "settings": {
                    "notifications": True,
                },
            },
            True,
        ),
        (
            {
                "id": 2,
                "username": "alex",
            },
            False,
        ),
        (
            {
                "id": 3,
                "username": "laura",
                "settings": {},
            },
            False,
        ),
        (
            {
                "id": 4,
                "username": "David",
                "settings": {
                    "notifications": False,
                },
            },
            False,
        ),
    ],
    ids=[
        "notifications_on",
        "no_settings",
        "empty_settings",
        "notifications_off",
    ],
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected