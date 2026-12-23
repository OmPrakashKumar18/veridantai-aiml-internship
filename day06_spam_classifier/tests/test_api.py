"""
Automated tests for SMS Spam Classification API.
"""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_spam_classification():
    """Test classification of a spam SMS."""

    response = client.post(
        "/classify",
        json={
            "message": (
                "Congratulations! You have won a free prize. "
                "Call now to claim your reward."
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["prediction"] == "spam"
    assert response.json()["model"] == "Linear SVM"


def test_ham_classification():
    """Test classification of a normal SMS."""

    response = client.post(
        "/classify",
        json={
            "message": (
                "Hey, are we still meeting today? "
                "Let me know when you reach home."
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["prediction"] == "ham"


def test_empty_message_validation():
    """Test rejection of an empty SMS."""

    response = client.post(
        "/classify",
        json={"message": ""}
    )

    assert response.status_code == 422


def test_missing_message_validation():
    """Test rejection when message field is missing."""

    response = client.post(
        "/classify",
        json={}
    )

    assert response.status_code == 422


def test_whitespace_message_validation():
    """Test rejection of whitespace-only SMS."""

    response = client.post(
        "/classify",
        json={"message": "   "}
    )

    assert response.status_code == 422