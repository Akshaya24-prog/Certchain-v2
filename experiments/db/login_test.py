import asyncio
from getpass import getpass

import asyncpg


async def main():
    host = input("Pooler host: ").strip()
    ref = input("Project ref: ").strip()
    password = getpass("spike_test password (stays hidden): ")

    conn = await asyncpg.connect(
        host=host, port=6543, database="postgres",
        user=f"spike_test.{ref}", password=password,
        ssl="require", statement_cache_size=0,
    )
    try:
        async with conn.transaction():
            await conn.execute("select set_config('app.spike', 'hello', true)")
            inside = await conn.fetchval("select current_setting('app.spike', true)")
            user = await conn.fetchval("select current_user")
        after = await conn.fetchval("select current_setting('app.spike', true)")
    finally:
        await conn.close()

    print("Logged in as:", user)
    print("Inside transaction:", inside)
    print("After transaction:", repr(after))
    print("RESULT:", "YES" if inside == "hello" and not after else "NO")


asyncio.run(main())