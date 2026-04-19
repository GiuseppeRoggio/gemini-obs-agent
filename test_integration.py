import asyncio
import os
from dotenv import load_dotenv

# Import delle librerie core
from google import genai
from twitchio.ext import commands
from obswebsocket import obsws, requests as obs_req

# Caricamento variabili d'ambiente dalla cartella principale
load_dotenv()

async def test_gemini():
    print("\n--- [1/3] TEST GEMINI ---")
    try:
        api_key = os.getenv("GEMINI_API_KEY")
        client = genai.Client(api_key=api_key)
        # Usiamo il modello Flash Live per il test
        model_id = "gemini-2.5-flash-native-audio" 
        
        # Configurazione: indichiamo esplicitamente AUDIO in una lista [1, 2]
        config = {"response_modalities":}
        
        async with client.aio.live.connect(model=model_id, config=config) as session:
            print(f"✅ Gemini Live API: Connessione stabilita con successo!")
    except Exception as e:
        print(f"❌ Gemini Error: {e}")

async def test_obs():
    print("\n--- [2/3] TEST OBS WEBSOCKET ---")
    try:
        password = os.getenv("OBS_PASSWORD")
        # OBS deve essere APERTO con WebSocket attivo sulla porta 4455
        ws = obsws("localhost", 4455, password)
        ws.connect()
        
        version = ws.call(obs_req.GetVersion())
        print(f"✅ OBS WebSocket: Connesso! (Versione OBS: {version.getObsVersion()})")
        ws.disconnect()
    except Exception as e:
        print(f"❌ OBS Error: Assicurati che OBS sia aperto. Errore: {e}")

class TwitchTestBot(commands.Bot):
    def __init__(self):
        channel_name = os.getenv("TWITCH_CHANNEL")
        token = os.getenv("TWITCH_TOKEN")
        # Il canale deve essere inserito in una lista [3, 4]
        super().__init__(
            token=token,
            prefix="!",
            initial_channels=[channel_name]
        )

    async def event_ready(self):
        print(f"✅ Twitch: Loggato con successo nel canale {self.nick}!")
        await self.close() 

async def main():
    # Eseguiamo i test sequenzialmente
    await test_obs()
    await test_gemini()
    
    print("\n--- [3/3] TEST TWITCH ---")
    bot = TwitchTestBot()
    try:
        await bot.start()
    except Exception as e:
        print(f"❌ Twitch Error: Verifica il Token OAuth e il nome canale. Errore: {e}")

if __name__ == "__main__":
    asyncio.run(main())