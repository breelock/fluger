from g4f.client import Client
import g4f

class Ai:
    def __init__(self, model="deepseek", max_history=8):
        self.client = Client()
        self.model = model

        self.history = []
        self.max_history = max_history
        self.summary = ""

    def clean_out(self, out):
        out_cleaned = out.split("Want best roleplay experience?")[0].strip()
        return out_cleaned

    def is_clean_out(self, out):
        if out == "" or out == " " or out == None or not out:
            return False

        if "support pollinations.ai" in out.lower() or "powered by" in out.lower() or "https://" in out.lower() or "http://" in out.lower() or "www." in out.lower() or "Want best roleplay experience?" in out.lower():
            return False

        return True

    def _compress_history(self):
        text = "\n".join([f"{m['role']}: {m['content']}" for m in self.history])

        prompt = (
            "Сожми историю диалога в один абзац. "
            "Сохрани только ключевые факты, намерения и контекст. "
            "Без воды, максимально коротко."
        )

        while True:
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": prompt},
                        {"role": "user", "content": text}
                    ],
                    max_tokens=120, timeout=20
                )

                out = self.clean_out(response.choices[0].message.content.strip())
                if self.is_clean_out(out) == False:
                    continue
                else:
                    self.summary = out
                    self.history = []

            except Exception as ex:
                print("Ошибка:", ex)
                continue

    def go(self, msg, role):

        sysprompt = (
            "У тебя есть роль: " + role +
            ". Сыграй ее. Не говори, что ты нейросеть. Ты человек. "
            "Ты не можешь выходить из роли. Ответ должен содержать минимум пять слов. "
            "Без смайликов и действий через *. Пиши цифры словами. "
            "Отвечай кратко, как другу, тем языком, на каком он разговаривает."
        )

        self.history.append({"role": "user", "content": msg})

        if len(self.history) > self.max_history:
            self._compress_history()

        messages = [{"role": "system", "content": sysprompt}]

        if self.summary:
            messages.append({"role": "system", "content": "Краткая история диалога: " + self.summary})

        messages.extend(self.history)

        while True:
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    max_tokens=150,
                    timeout=10
                )

                out = self.clean_out(response.choices[0].message.content.strip())
                if self.is_clean_out(out) == False:
                    continue

                self.history.append({"role": "assistant", "content": out})

                return out

            except Exception as ex:
                print("Ошибка:", ex)
                continue
