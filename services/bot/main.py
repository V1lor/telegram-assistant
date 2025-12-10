import asyncio
import logging
from common.config import settings

async def main():
    logging.basicConfig(level=logging.INFO)
    logging.info(f"Bot starting with token: {settings.BOT_TOKEN[:5]}***")
    while True:
        await asyncio.sleep(10)

if __name__ == "__main__":
    asyncio.run(main())