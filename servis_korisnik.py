# examples/3.1/servis_korisnik.py
from aiohttp import web

studenti = [
    {
        "id": 1,
        "ime": "Ivo",
        "ocjene": {"Raspodijeljeni sustavi": [4, 5], "Baze podataka": [3, 4, 4]},
    },
    {
        "id": 2,
        "ime": "Ana",
        "ocjene": {"Raspodijeljeni sustavi": [5, 5, 4], "Baze podataka": []},
    },
]


async def get_users(request):
    return web.json_response(studenti)


app = web.Application()
app.router.add_get("/korisnici", get_users)
web.run_app(app, host="localhost", port=8081)