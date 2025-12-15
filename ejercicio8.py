import json

equipos = [
    {
        "nombre": "Real Madrid",
        "pais": "España",
        "nivelAtaque": 95,
        "nivelDefensa": 88
    },
    {
        "nombre": "Manchester City",
        "pais": "Inglaterra",
        "nivelAtaque": 92,
        "nivelDefensa": 90
    },
    {
        "nombre": "Bayern Munich",
        "pais": "Alemania",
        "nivelAtaque": 90,
        "nivelDefensa": 87
    },
    {
        "nombre": "Paris Saint-Germain",
        "pais": "Francia",
        "nivelAtaque": 94,
        "nivelDefensa": 82
    },
    {
        "nombre": "Barcelona",
        "pais": "España",
        "nivelAtaque": 89,
        "nivelDefensa": 85
    }
]

json_equipos = json.dumps(equipos, indent=4)

print(json_equipos)