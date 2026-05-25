import asyncio
import logging
import os
from aiohttp import web

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config.config import load_config
from handlers.start import router as start_router
from handlers.games import router as games_router
from middlewares.language import LanguageMiddleware


async def health_check(request):
    return web.Response(text="✅ Bot ishlayapti!")


async def start_web_server():
    """Render uchun HTTP server - port ochadi."""
    app = web.Application()
    app.router.add_get("/", health_check)
    app.router.add_get("/health", health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", 10000))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    return runner


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )
    log = logging.getLogger(__name__)

    config = load_config()

    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=MemoryStorage())

    # Middlewares
    dp.message.middleware(LanguageMiddleware())
    dp.callback_query.middleware(LanguageMiddleware())

    # Routers
    dp.include_router(start_router)
    dp.include_router(games_router)

    # Web server (Render port uchun)
    runner = await start_web_server()
    log.info("✅ Bot ishga tushdi | Admin: %s", config.admin_username)

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()
        await runner.cleanup()
        log.info("Bot to'xtatildi.")


if __name__ == "__main__":
    asyncio.run(main())
