import asyncio


async def dohvati_brzinu(pokusaj, trajanja):
    await asyncio.sleep(trajanja[pokusaj - 1])
    return 54


async def dohvati_s_ponavljanjem(trajanja):
    for pokusaj in range(1, 4):
        try:
            brzina = await asyncio.wait_for(
                dohvati_brzinu(pokusaj, trajanja), timeout=0.3
            )
            print(f"Pokušaj {pokusaj}: {brzina} km/h")
            return brzina
        except asyncio.TimeoutError:
            print(f"Pokušaj {pokusaj}: timeout")
            if pokusaj < 3:
                pauza = 0.5 * 2 ** (pokusaj - 1)
                print(f"Ponavljam za {pauza:g} s")
                await asyncio.sleep(pauza)
    return None


async def main():
    for trajanja in ([0.8, 0.6, 0.1], [0.8, 0.6, 0.8]):
        print(f"\nTest s trajanjima {trajanja}")
        rezultat = await dohvati_s_ponavljanjem(trajanja)
        print(f"Rezultat: {rezultat}")


asyncio.run(main())