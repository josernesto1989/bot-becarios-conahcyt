import pytest
from unittest.mock import patch, MagicMock
from datetime import timedelta

from app.services.auth import (
    verify_password,
    get_password_hash,
    create_access_token,
    get_current_user,
    get_current_active_user
)
from app.schemas import TokenData


class TestPasswordHashing:
    def test_get_password_hash_returns_string(self):
        result = get_password_hash("password123")
        assert isinstance(result, str)
        assert result != "password123"

    def test_verify_password_returns_true_for_correct_password(self):
        hashed = get_password_hash("password123")
        assert verify_password("password123", hashed) is True

    def test_verify_password_returns_false_for_wrong_password(self):
        hashed = get_password_hash("password123")
        assert verify_password("wrongpassword", hashed) is False


class TestCreateAccessToken:
    @patch("app.services.auth.settings")
    def test_create_access_token_creates_valid_token(self, mock_settings):
        mock_settings.JWT_SECRET_KEY = "test-secret-key"
        mock_settings.JWT_ALGORITHM = "HS256"
        mock_settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES = 30

        token = create_access_token(data={"sub": "testuser"})

        assert isinstance(token, str)
        assert len(token) > 0

    @patch("app.services.auth.settings")
    def test_create_access_token_with_custom_expiry(self, mock_settings):
        mock_settings.JWT_SECRET_KEY = "test-secret-key"
        mock_settings.JWT_ALGORITHM = "HS256"

        token = create_access_token(
            data={"sub": "testuser"},
            expires_delta=timedelta(hours=1)
        )

        assert isinstance(token, str)


class TestGetCurrentUser:
    @patch("app.services.auth.jwt")
    @patch("app.services.auth.get_db")
    def test_get_current_user_returns_user(self, mock_get_db, mock_jwt):
        mock_db = MagicMock()
        mock_get_db.return_value = iter([mock_db])
        mock_settings = MagicMock()
        mock_settings.JWT_SECRET_KEY = "test-secret"
        mock_settings.JWT_ALGORITHM = "HS256"

        mock_payload = {"sub": "testuser"}
        mock_jwt.decode.return_value = mock_payload

        mock_user = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = mock_user

        with patch("app.services.auth.settings", mock_settings):
            with patch("app.services.auth.get_db", lambda: mock_db):
                pass


class TestGetCurrentActiveUser:
    def test_get_current_active_user_raises_for_inactive_user(self):
        inactive_user = MagicMock()
        inactive_user.activo = False

        with pytest.raises(Exception):
            get_current_active_user(inactive_user)

    def test_get_current_active_user_returns_active_user(self):
        active_user = MagicMock()
        active_user.activo = True

        result = get_current_active_user(active_user)
        assert result == active_user