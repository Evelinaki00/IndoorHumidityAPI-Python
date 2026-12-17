# Indoor Humidity API i Python

## Beskrivning

Detta projekt är ett REST API utvecklat med Python och FastAPI.

API:et hanterar mätningar av luftfuktighet inomhus. Det kan ta emot nya mätningar från en sensor och hämta den senaste lyckade registrerade mätningen.

Projektet är en individuell fördjupningsuppgift inom kursen Backend.

## Ansvarsområde

Mitt ansvarsområde i grupparbetet är luftfuktighet inomhus (Indoor Humidity).

API:et hanterar följande information:

- `deviceId` – Sensorns unika ID.
- `type` – Typ av mätning (humidity).
- `location` – Mätningens plats (inside).
- `value` – Uppmätt luftfuktighet.
- `unit` – Enhet (%).
- `timestamp` – Tidpunkt för mätningen inklusive tidszon.

## Installation och start

### 1. Klona projektet

```bash
git clone https://github.com/Evelinaki00/IndoorHumidityAPI-Python.git
cd IndoorHumidityAPI-Python
```

### 2. Skapa en virtuell miljö

```bash
py -m venv .venv
```

### 3. Aktivera miljön (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate
```

### 4. Installera beroenden

```bash
pip install -r requirements.txt
```

### 5. Starta API:et

```bash
uvicorn src.main:app --reload --port 8092
```

API:et körs då på:

`http://127.0.0.1:8092`

Swagger-dokumentationen finns på:

`http://127.0.0.1:8092/docs`

## API-endpoints

| Metod | Endpoint | Beskrivning |
|---|---|---|
| POST | `/api/measurements/inside/humidity` | Tar emot och sparar en ny mätning. |
| GET | `/api/measurements/inside/humidity` | Hämtar den senaste mätningen. |

## Exempel på JSON

```json
{
  "deviceId": "humidity-indoor-01",
  "type": "humidity",
  "location": "inside",
  "value": 45.5,
  "unit": "%",
  "timestamp": "2026-12-17T14:00:00+01:00"
}
```

## Validering

API:et kontrollerar att:

- Alla obligatoriska fält finns.
- `deviceId` inte är tomt.
- `type` är `humidity`.
- `location` är `inside`.
- Luftfuktigheten är mellan 0 och 100.
- Enheten är `%`.
- Tidsstämpeln är giltig och innehåller en tidszon.

Felaktiga mätningar nekas och sparas inte.

## Testning

API:et har testats manuellt med Swagger UI.
| Test                     | Förväntat resultat            | Resultat |
|---                       |---                            |---       |
| Skicka giltig mätning    | 201 Created                   | Godkänt |
| Hämta senaste mätning    | 200 OK                        | Godkänt |
| Luftfuktighet över 100   | 422 Unprocessable Content     | Godkänt |
| Tidsstämpel utan tidszon | 422 Unprocessable Content     | Godkänt |
| Tomt deviceId            | 422 Unprocessable Content     | Godkänt |
| Fel enhet (°C)           | 422 Unprocessable Content     | Godkänt |
| Ingen mätning finns      | 404 Not Found                 | Godkänt |
| Felaktig mätning ersätter inte tidigare mätning | Tidigare mätning finns kvar                                                       | Godkänt |