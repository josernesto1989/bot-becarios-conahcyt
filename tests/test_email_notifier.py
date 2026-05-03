import pytest
from unittest.mock import patch, MagicMock
from app.services.email_notifier import send_email, send_notification_email


class TestSendEmail:
    @patch("app.services.email_notifier.settings")
    def test_send_email_returns_false_when_no_smtp_user(self, mock_settings):
        mock_settings.SMTP_USER = ""
        mock_settings.SMTP_PASSWORD = ""
        mock_settings.EMAIL_FROM = "test@example.com"

        result = send_email("test@example.com", "Subject", "Body")

        assert result is False

    @patch("app.services.email_notifier.smtplib.SMTP")
    @patch("app.services.email_notifier.settings")
    def test_send_email_returns_true_on_success(self, mock_settings, mock_smtp):
        mock_settings.SMTP_USER = "user@example.com"
        mock_settings.SMTP_PASSWORD = "password"
        mock_settings.EMAIL_FROM = "from@example.com"
        mock_settings.SMTP_HOST = "smtp.gmail.com"
        mock_settings.SMTP_PORT = 587

        mock_server = MagicMock()
        mock_smtp.return_value.__enter__.return_value = mock_server

        result = send_email("to@example.com", "Test Subject", "Test Body")

        assert result is True
        mock_server.starttls.assert_called_once()
        mock_server.login.assert_called_once_with("user@example.com", "password")
        mock_server.send_message.assert_called_once()

    @patch("app.services.email_notifier.smtplib.SMTP")
    @patch("app.services.email_notifier.settings")
    def test_send_email_returns_false_on_exception(self, mock_settings, mock_smtp):
        mock_settings.SMTP_USER = "user@example.com"
        mock_settings.SMTP_PASSWORD = "password"
        mock_settings.EMAIL_FROM = "from@example.com"
        mock_settings.SMTP_HOST = "smtp.gmail.com"
        mock_settings.SMTP_PORT = 587

        mock_smtp.side_effect = Exception("Connection failed")

        result = send_email("to@example.com", "Subject", "Body")

        assert result is False


class TestSendNotificationEmail:
    @patch("app.services.email_notifier.send_email")
    def test_send_notification_email_calls_send_email(self, mock_send_email):
        mock_send_email.return_value = True

        result = send_notification_email("test@example.com", "ABC123456")

        assert result is True
        mock_send_email.assert_called_once()
        call_args = mock_send_email.call_args
        assert call_args[0][0] == "test@example.com"
        assert "ABC123456" in call_args[0][2]
        assert "Felicidades" in call_args[0][1]