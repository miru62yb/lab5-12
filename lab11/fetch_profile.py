"""Получение профиля пользователя GitHub по логину (GET-запрос)."""
import json
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().with_name("profile.json")


def fetch_profile(login):
    """Возвращает профиль (dict). ValueError — пустой логин или неверные данные."""
    login = login.strip()
    if not login:
        raise ValueError("логин не может быть пустым")
    url = "https://api.github.com/users/" + urllib.parse.quote(login, safe="")
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-lab11",
    })
    with urllib.request.urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    if type(data) is not dict or type(data.get("login")) is not str:
        raise ValueError("ответ не содержит строкового поля login")
    return data


def main():
    login = input("Логин GitHub: ")
    try:
        profile = fetch_profile(login)
    except urllib.error.HTTPError as e:  
        print(f"Ошибка HTTP {e.code}: {e.reason}")
        return
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"Сетевая ошибка или таймаут: {e}")
        return
    except ValueError as e:  
        print(f"Ошибка данных: {e}")
        return
    try:
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(profile, f, ensure_ascii=False, indent=2)
    except OSError as e:
        print(f"Ошибка записи файла: {e}")
        return
    print(f"Профиль {profile['login']} сохранён в profile.json")


if __name__ == "__main__":
    main()
