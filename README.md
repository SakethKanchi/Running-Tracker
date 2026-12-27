<img src="docs/banner.webp" alt="Running Tracker banner">

# Running Tracker

A CS515 course project with a Flask REST API and a web dashboard for managing users and recording runs.

![Dashboard with forms for managing users and their runs](docs/dashboard.png)

![All Users view showing an example user returned by the API](docs/users.png)

## Features

- Register, list, look up, and delete users.
- Record a run with a date, time, and distance, then view a user's run history.
- Check the API with `GET /health`.

## How it works

The dashboard sends requests to the API and displays the responses. The API assigns each user a UUID, which the dashboard uses to look up users and runs.

| Method | API route | Action |
| --- | --- | --- |
| `POST` | `/user` | Register a user with `name` and `age` |
| `GET` | `/users` | List users |
| `GET`, `DELETE` | `/user/<user_id>` | Look up or delete a user |
| `PUT`, `GET` | `/runs/<user_id>` | Add a run or list a user's runs |
| `GET` | `/health` | Check the API |

## Run it

From the repository root, with [uv](https://docs.astral.sh/uv/) installed:

```sh
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python main.py
```

Open the dashboard at <http://127.0.0.1:8000>. The API is at <http://127.0.0.1:5000>.

## Project structure

- `app.py`: REST endpoints and in-memory data.
- `ui.py` and `templates/`: dashboard routes and HTML templates.
- `main.py`: local launcher for both services.

## Limits

All user and run data lives in memory and is lost when the API restarts. The API has no authentication and the launcher starts development servers. Run it locally only.

## Credits

CS515 course project by Saketh Reddy Kanchi.
