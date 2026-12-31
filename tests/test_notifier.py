"""Tests for the Telegram notifier (HTTP is mocked, nothing is sent)."""

import config
import notifier


def test_disabled_when_not_configured(monkeypatch):
    monkeypatch.setattr(config, "TELEGRAM_BOT_TOKEN", "")
    monkeypatch.setattr(config, "TELEGRAM_CHAT_ID", "")
    assert notifier.TelegramNotifier().send("hello") is False


def test_send_posts_with_timeout(monkeypatch):
    monkeypatch.setattr(config, "TELEGRAM_BOT_TOKEN", "test-token")
    monkeypatch.setattr(config, "TELEGRAM_CHAT_ID", "12345")
    calls = {}

    class FakeResponse:
        status_code = 200

    def fake_post(url, data=None, timeout=None):
        calls["url"] = url
        calls["data"] = data
        calls["timeout"] = timeout
        return FakeResponse()

    monkeypatch.setattr(notifier.requests, "post", fake_post)
    assert notifier.TelegramNotifier().send("hello") is True
    assert calls["data"] == {"chat_id": "12345", "text": "hello"}
    assert calls["timeout"] == 10
