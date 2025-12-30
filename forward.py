from telethon import TelegramClient
import asyncio

# ===== API CREDENTIALS =====
api_id = 39872035
api_hash = "21f3847e26a026e267208830c06d162b"

# ===== CHANNEL IDS =====
SOURCE_CHANNEL = -1002054607099
DEST_CHANNEL = -1003658587219

# ===== SETTINGS =====
BATCH_SIZE = 100        # messages per batch
DELAY_BETWEEN_MSG = 0.7 # seconds (anti-flood)
DELAY_BETWEEN_BATCH = 20  # seconds

client = TelegramClient("channel_forwarder", api_id, api_hash)

last_message_id = 0


async def main():
    global last_message_id
    await client.start()
    print("🚀 Auto forwarder started")

    while True:
        messages = []

        async for msg in client.iter_messages(
            SOURCE_CHANNEL,
            min_id=last_message_id,
            limit=BATCH_SIZE,
            reverse=True
        ):
            messages.append(msg)

        if not messages:
            print("✅ ALL messages forwarded!")
            break

        for msg in messages:
            try:
                await client.forward_messages(
                    DEST_CHANNEL,
                    msg,
                    SOURCE_CHANNEL
                )
                last_message_id = msg.id
                print(f"Forwarded ID {msg.id}")
                await asyncio.sleep(DELAY_BETWEEN_MSG)

            except Exception as e:
                print("⚠️ Error:", e)
                await asyncio.sleep(10)

        print(f"⏸ Batch done. Sleeping {DELAY_BETWEEN_BATCH}s...\n")
        await asyncio.sleep(DELAY_BETWEEN_BATCH)


client.loop.run_until_complete(main())