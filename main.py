from speech import Speech
from ai import Ai
import asyncio
from playsound import playsound
import os
import config
import webbrowser
import subprocess
import ctypes
import psutil
import pyvolume
import speech_recognition as sr

async def play_answer(spch: Speech, text: str):
    flpth = await spch.go(text)

    loop = asyncio.get_running_loop()
    await loop.run_in_executor(None, playsound, flpth)

    os.remove(flpth)

def set_volume(level: float):
    pyvolume.custom(percent=level)

def go_commands(text: str) -> bool:
    text = text.lower()

    if "отказано" in text:
        return False

    elif "открой youtube" in text or "открой ютуб" in text or "запусти youtube" in text or "запусти ютуб" in text:
        webbrowser.open("https://youtube.com")

    elif "открой телеграм" in text or "открыть telegram" in text or "запусти телеграм" in text or "запусти telegram" in text:
        paths = [
            r"C:\Users\%USERNAME%\AppData\Roaming\Telegram Desktop\Telegram.exe",
            r"C:\Program Files\Telegram Desktop\Telegram.exe",
            r"C:\Users\%USERNAME%\AppData\Roaming\Telegram Desktop\AyuGram.exe",
            r"C:\Program Files\Telegram Desktop\AyuGram.exe",
            r"C:\Users\%USERNAME%\AppData\Roaming\AyuGram Desktop\AyuGram.exe",
            r"C:\Program Files\AyuGram Desktop\AyuGram.exe"
        ]

        for path in paths:
            try:
                subprocess.Popen(os.path.expandvars(path))
                return True
            except FileNotFoundError:
                continue

    elif "закрой телеграм" in text or "закрой telegram" in text or "выключи телеграм" in text or "выключи telegram" in text:
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'] == "Telegram.exe" or proc.info['name'] == "AyuGram.exe":
                    proc.terminate()
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

    elif "открой дискорд" in text or "открыть discord" in text or "запусти дискорд" in text or "запусти discord" in text:
        paths = [
            r"C:\Users\%USERNAME%\AppData\Local\Discord\Update.exe"
        ]
        for path in paths:
            try:
                subprocess.Popen(
                    [os.path.expandvars(path), "--processStart", "Discord.exe"]
                )
                return True
            except FileNotFoundError:
                continue

    elif "закрой дискорд" in text or "закрой discord" in text or "выключи дискорд" in text or "выключи discord" in text:
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'] == "Discord.exe":
                    proc.terminate()
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

    elif "открой переводчик" in text or "запусти переводчик" in text:
        webbrowser.open("https://deepl.com/")

    elif "открой чат гпт" in text or "открой chatgpt" in text or "открой чатгпт" in text or "запусти чат гпт" in text or "запусти chatgpt" in text or "запусти чатгпт" in text:
        webbrowser.open("https://chatgpt.com/")

    elif "открой гугл" in text or "открой хром" in text or "открой браузер" in text or "открой chrome" in text or "открой google" in text or "запусти гугл" in text or "запусти хром" in text or "запусти браузер" in text or "запусти chrome" in text or "запусти google" in text:
        webbrowser.open("https://google.com")

    elif "открой steam" in text or "открой стим" in text or "запусти steam" in text or "запусти стим" in text:
        subprocess.Popen(r"C:\Program Files (x86)\Steam\Steam.exe")

    elif "открой spotify" in text or "открой спотифай" in text or "запусти spotify" in text or "запусти спотифай" in text:
        subprocess.Popen(
            r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
            shell=True
        )

    elif "закрой спотифай" in text or "закрой spotify" in text or "выключи спотифай" in text or "выключи spotify" in text:
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'] == "Spotify.exe":
                    proc.terminate()
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

    elif "открой калькулятор" in text or "запусти калькулятор" in text:
        subprocess.Popen("calc")

    elif "открой проводник" in text or "запусти проводник" in text:
        subprocess.Popen("explorer")

    elif "сверни все окна" in text or "сверни все ок" in text or "верни все окна" in text or "верни все ок" in text:
        ctypes.windll.user32.keybd_event(0x5B, 0, 0, 0)   # Win
        ctypes.windll.user32.keybd_event(0x44, 0, 0, 0)   # D
        ctypes.windll.user32.keybd_event(0x44, 0, 2, 0)
        ctypes.windll.user32.keybd_event(0x5B, 0, 2, 0)

    elif "выключи звук" in text or "громкость ноль" in text or "звук ноль" in text or "громкость 0" in text or "звук 0" in text:
        set_volume(0)

    elif "звук двадцать пять" in text or "громкость двадцать пять" in text or "звук 25" in text or "громкость 25" in text:
        set_volume(25)

    elif "звук пятьдесят" in text or "громкость пятьдесят" in text or "звук 50" in text or "громкость 50" in text:
        set_volume(50)

    elif "звук семьдесят пять" in text or "громкость семьдесят пять" in text or "звук 75" in text or "громкость 75" in text:
        set_volume(75)

    elif "звук сто" in text or "громкость сто" in text or "звук 100" in text or "громкость 100" in text:
        set_volume(100)

    elif "выстрел" in text:
        ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)
        ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)

    elif "открой пабг" in text or "го в пабг" in text or "запусти пабг" in text or "открой pubg" in text or "го в pubg" in text or "запусти pubg" in text:
        os.startfile("steam://rungameid/578080")
        
    else:
        return False

    return True

async def main():
    print("Запускаю...")
    r = sr.Recognizer()
    aid = Ai("deepseek")
    spch = Speech(config.client_auth_token, config.character_id, config.voice_id)
    # ok_path = await spch.go(config.ok_word)

    # greetings
    # await play_answer(spch, config.greetings)

    try:
        while True:
            try:
                with sr.Microphone() as source2:
                    r.adjust_for_ambient_noise(source2, duration=0.2)
                    print("Слушаю...")
                    audio2 = r.listen(source2)

                    MyText = r.recognize_google(audio2, language="ru-RU").lower()

                    if (MyText.startswith(config.wakeword.lower()) == False):
                        continue

                    print("Вы: " + MyText)

                    if go_commands(MyText.replace(config.wakeword.lower(), "").strip()) == True:
                        # print("Собеседник: " + config.ok_word)
                        # loop = asyncio.get_running_loop()
                        # await loop.run_in_executor(None, playsound, ok_path)
                        continue

                    # answer = aid.go(str(input(">>> ")), config.role)
                    answer = aid.go(MyText, config.role)
                    print("Собеседник: " + answer)
                    await play_answer(spch, answer)
                    
            except sr.RequestError as e:
                print("Ошибка запроса к сервису Google STT:", e)
                
            except sr.UnknownValueError:
                print("Не удалось распознать речь")

            except Exception as e:
                print(str(e))
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    asyncio.run(main())