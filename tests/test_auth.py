"""Тесты регистрации."""
from src.auth import register

def test_register():
    result = register("test@example.com", "password123")
    assert result["status"] == "registered"
