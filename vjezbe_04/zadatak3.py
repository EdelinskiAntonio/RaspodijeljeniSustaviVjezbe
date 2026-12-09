import asyncio


async def dohvati_brzinu(kamera_id):
    trajanje, brzina = {
        1: (0.2, 48),
        2: (2.0, 65),
        3: (0.1, None),
        4: (0.4, 52),
    }[kamera_id]

    await asyncio.sleep(trajanje)
    if brzina is None:
        raise ConnectionError("Greška veze")
    return brzina


async def obradi_ocitanje(kamera_id):
    try:
        brzina = await asyncio.wait_for(dohvati_brzinu(kamera_id), timeout=1)
        return brzina, f"{brzina} km/h"
    except asyncio.TimeoutError:
        return None, "Timeout"
    except ConnectionError:
        return None, "Greška veze"


async def main():
    rezultati = await asyncio.gather(*(obradi_ocitanje(i) for i in range(1, 5)))

    uspjesne_brzine = []
    for kamera_id, (brzina, poruka) in enumerate(rezultati, start=1):
        print(f"Kamera {kamera_id}: {poruka}")
        if brzina is not None:
            uspjesne_brzine.append(brzina)

    if uspjesne_brzine:
        prosjek = sum(uspjesne_brzine) / len(uspjesne_brzine)
        print(f"Prosjek: {prosjek:g} km/h")
    else:
        print("Nema uspješnih očitanja.")


asyncio.run(main())