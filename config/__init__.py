"""Configuração do aplicativo (lida do ambiente / .env)."""

from config.settings import Settings, load_settings

__all__ = ["Settings", "load_settings"]
