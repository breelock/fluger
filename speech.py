import asyncio
import uuid
from PyCharacterAI import get_client
import os
import tempfile

class Speech:
    def __init__(self, client_auth_token, character_id, voice_id, character_name="bot"):
        self.client_auth_token = client_auth_token
        self.character_id = character_id
        self.voice_id = voice_id
        self.character_name = character_name

        self.client = None

    async def _init_client(self):
        if self.client is None:
            self.client = await get_client(token=self.client_auth_token)

    async def go(self, text: str):
        while True:
            try:
                await self._init_client()

                character = await self.client.character.edit_character(self.character_id, self.character_name, text, default_voice_id=self.voice_id)
                chat, _ = await self.client.chat.create_chat(self.character_id)
                chat_id = chat.chat_id
                turns = await self.client.chat.fetch_all_messages(chat_id)
                turn = turns[-1]
                turn_id = turn.turn_id
                candidate_id = turn.primary_candidate_id
                speech = await self.client.utils.generate_speech(chat_id, turn_id, candidate_id, self.voice_id)

                filepath = os.path.join(tempfile.gettempdir(), f"{uuid.uuid4()}.mp3")
                with open(filepath, 'wb') as f:
                    f.write(speech)

                return filepath
            except Exception as e:
                print(str(e))
