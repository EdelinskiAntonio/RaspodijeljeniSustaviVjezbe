import asyncio
import aiohttp

async def dohvati_cinjenicu(sesija):
    async with sesija.get("https://catfact.ninja/fact") as odgovor:
        odgovor.raise_for_status()
        return await odgovor.json()

async def main():
    async with aiohttp.ClientSession() as sesija:
        cinjenice = await asyncio.gather(
            *(dohvati_cinjenicu(sesija) for _ in range(5))
        )
    najdulja = max(cinjenice, key=lambda cinjenica: cinjenica["length"])
    print(f"broj zahtjeva: {len(cinjenice)}")
    for broj, cinjenica in enumerate(cinjenice, start=1):
        print(f"{broj}. {cinjenica['fact']}")
    print(f"Najdulja cinjenica: {najdulja['fact']} (duljina: {najdulja['length']})")

asyncio.run(main())