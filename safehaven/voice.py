"""Voice assistant helper for ElevenLabs-style integrations."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Dict, Optional

import urllib.request


@dataclass
class VoiceConfig:
    api_key: str
    voice_id: str
    language: str = "en"


class VoiceAssistant:
    """Minimal helper around ElevenLabs Text-to-Speech API."""

    BASE_URL = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    def __init__(self, config: Optional[VoiceConfig] = None):
        if config is None:
            api_key = os.getenv("ELEVENLABS_API_KEY", "demo-key")
            voice_id = os.getenv("ELEVENLABS_VOICE_ID", "21m00Tcm4TlvDq8ikWAM")
            config = VoiceConfig(api_key=api_key, voice_id=voice_id)
        self.config = config

    def build_request(self, message: str, *, stability: float = 0.4, similarity_boost: float = 0.5) -> Dict:
        return {
            "text": message,
            "voice_settings": {
                "stability": stability,
                "similarity_boost": similarity_boost,
            },
            "model_id": "eleven_multilingual_v2",
        }

    def synthesize(self, message: str) -> bytes:
        payload = json.dumps(self.build_request(message)).encode("utf-8")
        request = urllib.request.Request(
            self.BASE_URL.format(voice_id=self.config.voice_id),
            data=payload,
            headers={
                "Content-Type": "application/json",
                "xi-api-key": self.config.api_key,
            },
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read()
