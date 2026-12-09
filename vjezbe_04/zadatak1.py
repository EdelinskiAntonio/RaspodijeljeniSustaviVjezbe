import asyncio
import time

async def posalji_zahtjev(kamera_id, trajanje):
    print("Saljem zahtjev kameri {kamera_id}")
    await asyncio.sleep(trajanje)
    print("Primio odgovor od kamere {kamera_id}")
    return kamera_id


async def main():
    kamere = [(1, 3), (2, 1), (3, 2)]

    print("Sekvencijalno izvodenje")
    pocetak = time.perf_counter()
    rezultati = []
    for kamera_id, trajanje in kamere:
        odgovor = await posalji_zahtjev(kamera_id, trajanje)
        rezultati.append(odgovor)
    print(f"Rezultati: {rezultati}", f"Vrijeme izvodenja: {time.perf_counter() - pocetak:.2f} sekundi")

    print("\nKonkuretno izvodenje")
    pocetak = time.perf_counter()
    rezultati = await asyncio.gather(
        *(posalji_zahtjev(kamera_id, trajanje) for kamera_id, trajanje in kamere)
        )
    print(f"Rezultati: {rezultati}", f"Vrijeme izvodenja: {time.perf_counter() - pocetak:.2f} sekundi")

    
asyncio.run(main())