# examples/3.3/servis_izvjestaj.py
import asyncio
from functools import partial
from aiohttp import ClientSession, web

# korutina
async def get_report(request, session):
    async with session.get("http://localhost:8081/korisnici") as odgovor:
        odgovor.raise_for_status()
        studenti = await odgovor.json()
    izvjestaj = []
    for student in studenti:
        prosjeci = {}
        for kolegij, ocjene in student["ocjene"].items():
            prosjeci[kolegij] = round(sum(ocjene) / len(ocjene), 2) if ocjene else None
        izvjestaj.append({"id": student["id"], "ime": student["ime"], "prosjeci": prosjeci})
    return web.json_response(izvjestaj) # vraća rječnik studenata s prosjecima ocjena


async def main():
    async with ClientSession() as session:
        app = web.Application()
        app.router.add_get("/izvjestaj", partial(get_report, session=session))
        # AppRunner upravlja pokretanjem i gašenjem poslužitelja
        runner = web.AppRunner(app)
        # Priprema aplikaciju za obradu HTTP zahtjeva u aktivnom event loopu.
        await runner.setup()
        try:
            # TCPSite određuje na kojoj će adresi i TCP portu servis slušati.
            site = web.TCPSite(runner, "localhost", 8080)
            # Otvara port 8080. Dolazni GET /izvjestaj sada pokreće get_report().
            await site.start()

            # main() ovdje čeka prekid, a event loop za to vrijeme obrađuje zahtjeve.
            await asyncio.Event().wait()
        finally:
            # Pri gašenju prestaje prihvaćati nove veze i oslobađa resurse poslužitelja.
            await runner.cleanup()


asyncio.run(main())