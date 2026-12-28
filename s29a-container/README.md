English | [Русский](#русский)

# Lesson 32. Inside a Container That Runs as Root

## What it is

One small service in a container, twice: started as root, and started as its own user. Next to it lies a backup key that only root may read. The first one reads it, the second doesn't, and the difference is two lines in the Dockerfile.

`app.py` is the service, `Dockerfile.before` and `Dockerfile.after` are the two recipes. `prepare.sh`, `show.sh` and `clean.sh` run the whole video on Linux with an ordinary Docker (not rootless): they use a folder of the server instead of a volume.

You need Docker. On Mac and Windows that's Docker Desktop, free for yourself, for learning and for small companies. On Windows use WSL, see the [main README](../README.md#windows).

The key and the password are made up. The first build downloads the image `python:3.14-alpine` from Docker Hub. The service opens its port on 127.0.0.1 only.

## Level 1. Repeat the lesson

Build two images:

```sh
cd s29a-container
docker build -t invoices:before -f Dockerfile.before .
docker build -t invoices:after -f Dockerfile.after .
```

The only difference between them:

```text
> RUN adduser -D -H -u 10001 app
> USER 10001
```

Put a key into a volume. Only root may read it:

```sh
docker volume create shared
docker run --rm -v shared:/shared invoices:before sh -c "echo BACKUP_KEY=training-only-not-real > /shared/backup.key; chmod 600 /shared/backup.key"
```

Read it from each image:

```sh
docker run --rm -v shared:/shared invoices:before cat /shared/backup.key
docker run --rm -v shared:/shared invoices:after cat /shared/backup.key
```

The first shows the key, the second is refused:

```text
BACKUP_KEY=training-only-not-real
cat: can't open '/shared/backup.key': Permission denied
```

## Level 2. Change one thing

Forbid the container to change its disk and ask Python for a temporary file:

```sh
docker run --rm --read-only invoices:after python3 -c "import tempfile; print(tempfile.NamedTemporaryFile().name)"
```

You get the error `No usable temporary directory found`. Keep `--read-only` and make the command print a file name.

## How to clean up

```sh
docker volume rm shared
docker rmi invoices:before invoices:after
```

If you want to see the whole video on Linux, that's these three, and the last one cleans up:

```sh
sh prepare.sh
sh show.sh
sh clean.sh
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Cannot connect to the Docker daemon` | Docker isn't running. Open Docker Desktop and wait a minute |
| `after` shows the key too | the image was built from the old recipe: build again and check `-f Dockerfile.after` |
| `No such file or directory` | the key isn't in the volume yet, or the volume has another name |
| `port is already allocated` | `show.sh` is running twice: `docker rm -f invoices` |

---

<a id="русский"></a>

# Урок 32. Контейнер от root: что вор увидит изнутри

## Что это

Один маленький сервис в контейнере, дважды: запущен от root и запущен от своего пользователя. Рядом лежит ключ от копий, который может читать только root. Первый его читает, второй нет, а разница две строки в Dockerfile.

`app.py` это сервис, `Dockerfile.before` и `Dockerfile.after` два рецепта. `prepare.sh`, `show.sh` и `clean.sh` показывают весь ролик на Linux с обычным Docker (не rootless): там вместо тома папка сервера.

Нужен Docker. На Mac и Windows это Docker Desktop, для себя, учёбы и небольших компаний он бесплатен. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Ключ и пароль выдуманы. Первая сборка скачивает образ `python:3.14-alpine` из Docker Hub. Сервис открывает порт только на 127.0.0.1.

## Уровень 1. Повторить показ

Соберите два образа:

```sh
cd s29a-container
docker build -t invoices:before -f Dockerfile.before .
docker build -t invoices:after -f Dockerfile.after .
```

Вся разница между ними:

```text
> RUN adduser -D -H -u 10001 app
> USER 10001
```

Положите в том ключ, который может читать только root:

```sh
docker volume create shared
docker run --rm -v shared:/shared invoices:before sh -c "echo BACKUP_KEY=training-only-not-real > /shared/backup.key; chmod 600 /shared/backup.key"
```

Прочитайте его из каждого образа:

```sh
docker run --rm -v shared:/shared invoices:before cat /shared/backup.key
docker run --rm -v shared:/shared invoices:after cat /shared/backup.key
```

Первый показывает ключ, второй получает отказ:

```text
BACKUP_KEY=training-only-not-real
cat: can't open '/shared/backup.key': Permission denied
```

## Уровень 2. Изменить одно

Запретите контейнеру менять диск и попросите у Python временный файл:

```sh
docker run --rm --read-only invoices:after python3 -c "import tempfile; print(tempfile.NamedTemporaryFile().name)"
```

Появится ошибка `No usable temporary directory found`. Не убирая `--read-only`, добейтесь, чтобы команда напечатала имя файла.

## Как убрать за собой

```sh
docker volume rm shared
docker rmi invoices:before invoices:after
```

Весь ролик на Linux это три команды, последняя убирает за собой:

```sh
sh prepare.sh
sh show.sh
sh clean.sh
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Cannot connect to the Docker daemon` | Docker не запущен. Откройте Docker Desktop и подождите минуту |
| `after` тоже показывает ключ | образ собран по старому рецепту: соберите снова и проверьте `-f Dockerfile.after` |
| `No such file or directory` | ключа в томе ещё нет, или у тома другое имя |
| `port is already allocated` | `show.sh` запущен дважды: `docker rm -f invoices` |

---

## Answer / Ответ

<details>
<summary>English</summary>

```sh
docker run --rm --read-only --tmpfs /tmp invoices:after python3 -c "import tempfile; print(tempfile.NamedTemporaryFile().name)"
```

`--tmpfs /tmp` is a folder in memory. It disappears together with the container, so a thief can't leave anything behind in it.

</details>

<details>
<summary>По-русски</summary>

```sh
docker run --rm --read-only --tmpfs /tmp invoices:after python3 -c "import tempfile; print(tempfile.NamedTemporaryFile().name)"
```

`--tmpfs /tmp` это папка в памяти. Она исчезает вместе с контейнером, и вор ничего в ней не оставит надолго.

</details>
