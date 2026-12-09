import asyncio
import time

async def obradi_zahtjev(broj, semafor, stanje):
    async with semafor:
        stanje["aktivni"] += 1
        try:
            stanje["maksimum"] = max(stanje["maksimum"], stanje["aktivni"])
            print(f"Zahtjev {broj} je započeo. Aktivni zahtjevi: {stanje['aktivni']}")
            await asyncio.sleep(1)  # Simulacija obrade zahtjeva
        except Exception as e:
            print(f"Zahtjev {broj} je dobio grešku: {e}")
        finally:
            print(f"Zahtjev {broj} je završio. Aktivni zahtjevi: {stanje['aktivni']}")
            stanje["aktivni"] -= 1

async def main():
    for limit in(3,4):
        semafor = asyncio.Semaphore(limit)
        stanje = {"aktivni": 0, "maksimum": 0}
        pocetak  = time.perf_counter()

        await asyncio.gather(*(obradi_zahtjev(i, semafor, stanje) for i in range(1,9)))
        trajajne = time.perf_counter() - pocetak
        print(f"Vrijeme izvršavanja za limit {limit}: {trajajne:.2f} sekundi")


asyncio.run(main())
