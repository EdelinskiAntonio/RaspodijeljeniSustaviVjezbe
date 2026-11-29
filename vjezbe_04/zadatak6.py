import asyncio
import aiohttp

SIMULACIJA = True
URL = "https://catfact.ninja/fact"


async def dohvati(sesija, broj, pokusaj):
    if SIMULACIJA:
        if broj == 2 and pokusaj == 1:
            await asyncio.sleep(3)
        if broj == 5:
            return 503, None
        return 200, f"Činjenica broj {broj}"

    async with sesija.get(URL) as odgovor:
        if odgovor.status != 200:
            return odgovor.status, None
        podaci = await odgovor.json()
        return 200, podaci["fact"]


async def obradi_zahtjev(sesija, semafor, broj):
    for pokusaj in range(1, 4):
        try:
            async with semafor:
                status, cinjenica = await asyncio.wait_for(
                    dohvati(sesija, broj, pokusaj), timeout=2
                )

            if status == 200:
                return True, pokusaj, cinjenica

            razlog = f"HTTP {status}"
            if status != 503:
                return False, pokusaj, razlog

        except asyncio.TimeoutError:
            razlog = "Timeout"
        except (aiohttp.ClientError, ValueError, KeyError) as greska:
            return False, pokusaj, str(greska)

        if pokusaj < 3:
            pauza = 0.5 * 2 ** (pokusaj - 1)
            print(f"Zahtjev {broj}: {razlog}, ponavljanje za {pauza:g} s")
            await asyncio.sleep(pauza)

    return False, 3, razlog


async def main():
    semafor = asyncio.Semaphore(3)
    async with aiohttp.ClientSession() as sesija:
        rezultati = await asyncio.gather(
            *(obradi_zahtjev(sesija, semafor, i) for i in range(1, 9))
        )

    uspjesni = 0
    ukupno_pokusaja = 0
    for broj, (uspjeh, pokusaji, poruka) in enumerate(rezultati, start=1):
        uspjesni += int(uspjeh)
        ukupno_pokusaja += pokusaji
        print(f"Zahtjev {broj}: {pokusaji} pokušaj(a), {poruka}")

    print(f"Uspješni: {uspjesni}")
    print(f"Neuspješni: {len(rezultati) - uspjesni}")
    print(f"Ukupno pokušaja: {ukupno_pokusaja}")


asyncio.run(main())