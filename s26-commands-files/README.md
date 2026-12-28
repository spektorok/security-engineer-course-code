English | [Русский](#русский)

# Lesson 27. File Uploads: How a Picture's Name Becomes a Command

## What it is

A site takes an avatar and trusts the file's name. With a name like `../site/index.html` a visitor replaces the home page. The fixed version makes its own name, looks inside the file and says itself what it is.

`before.py` has three mistakes about one file name, `after.py` is fixed, `common.py` is the rest of the site, `imginfo.py` plays an outside program that reads pictures. `make_files.py` makes the files you send, `restore.py` and `paths.py` are for the second half of the video: a file whose content gives orders, and a table of ways to check a path. `pdf-part.txt` is for level 2.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

`before.py` really runs a command that comes in a file name. It listens on 127.0.0.1 only and refuses requests from other sites, but stop it as soon as you're done. Send such files only to your own service.

## Level 1. Repeat the lesson

Window 1. Make the files and start the site with holes:

```sh
cd s26-commands-files
python3 make_files.py
python3 before.py
```

Window 2, same folder. The home page, then a file with a clever name, then the home page again:

```sh
curl -s http://127.0.0.1:8026/
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@card.html;filename=../site/index.html'
curl -s http://127.0.0.1:8026/
```

```text
<h1>Profiles: the real home page</h1>
not a PNG
<h1>This page was uploaded as an avatar</h1><script>document.title='script is running'</script>
```

Press Ctrl+C in window 1 and start the fixed version:

```sh
python3 after.py
```

Run the same three commands. The home page stays where it was:

```text
<h1>Profiles: the real home page</h1>
only PNG pictures
<h1>Profiles: the real home page</h1>
```

And an honest picture is still accepted:

```sh
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@cat.png'
```

```text
PNG 64x64
id=<number>
```

## Level 2. Change one thing

Let `after.py` accept PDF too. A PDF starts with the bytes `%PDF-`. The four lines are ready in `pdf-part.txt`: paste them into `upload`, above the PNG check, and keep the indent. Restart the site.

Before you send these, write down which will be accepted and what happens to the home page:

```sh
printf '%%PDF-1.4 test' > a.pdf
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@a.pdf'
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@a.pdf;filename=../site/index.html'
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@card.html;filename=file.pdf'
curl -s http://127.0.0.1:8026/
```

If you want more: give the PDF back in `download`, so that the browser saves it and doesn't open it on your site. Which two headers do you need?

## How to clean up

Press Ctrl+C in window 1, then:

```sh
rm -r work
rm cat.png card.html both.png a.pdf
```

If you ran `restore.py` too, delete the `profile` and `changed` files it made.

## If something goes wrong

| You see | What to do |
|---|---|
| `send a form with a file` | the command has no `-F` with a file |
| the PDF gets `only PNG pictures` | your lines stand below the PNG check |
| the home page was replaced in `after.py` | the file is written before the check, or the stranger's name got into the path |

---

<a id="русский"></a>

# Урок 27. Загрузка файлов: как имя картинки становится командой

## Что это

Сайт принимает аватар и верит имени файла. С именем вроде `../site/index.html` посетитель подменяет главную страницу. Исправленная версия придумывает имя сама, смотрит внутрь файла и сама говорит, что это такое.

В `before.py` три ошибки про одно имя файла, `after.py` исправлен, `common.py` это остальная часть сайта, `imginfo.py` играет внешнюю программу для картинок. `make_files.py` делает файлы, которые вы отправляете, `restore.py` и `paths.py` для второй половины ролика: файл, содержимое которого командует, и таблица способов проверить путь. `pdf-part.txt` для уровня 2.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

`before.py` на самом деле выполняет команду, которая пришла в имени файла. Он слушает только 127.0.0.1 и отказывает запросам с других сайтов, но выключите его сразу, как закончите. Такие файлы отправляйте только своему сервису.

## Уровень 1. Повторить показ

Окно 1. Сделайте файлы и запустите сайт с дырами:

```sh
cd s26-commands-files
python3 make_files.py
python3 before.py
```

Окно 2, та же папка. Главная страница, потом файл с хитрым именем, потом снова главная:

```sh
curl -s http://127.0.0.1:8026/
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@card.html;filename=../site/index.html'
curl -s http://127.0.0.1:8026/
```

```text
<h1>Profiles: the real home page</h1>
not a PNG
<h1>This page was uploaded as an avatar</h1><script>document.title='script is running'</script>
```

Ctrl+C в окне 1, запустите исправленную версию:

```sh
python3 after.py
```

Повторите те же три команды. Главная осталась на месте:

```text
<h1>Profiles: the real home page</h1>
only PNG pictures
<h1>Profiles: the real home page</h1>
```

А честная картинка по-прежнему принимается:

```sh
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@cat.png'
```

```text
PNG 64x64
id=<number>
```

## Уровень 2. Изменить одно

Пусть `after.py` принимает ещё и PDF. Он начинается с байтов `%PDF-`. Четыре строки готовы в `pdf-part.txt`: вставьте их в `upload` над проверкой PNG, отступ оставьте. Перезапустите сайт.

До отправки запишите, какие файлы примут и что будет с главной:

```sh
printf '%%PDF-1.4 test' > a.pdf
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@a.pdf'
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@a.pdf;filename=../site/index.html'
curl -s http://127.0.0.1:8026/avatar -F 'avatar=@card.html;filename=file.pdf'
curl -s http://127.0.0.1:8026/
```

Хотите дальше: отдайте PDF обратно в `download` так, чтобы браузер его сохранял, а не открывал на вашем сайте. Какие два заголовка нужны?

## Как убрать за собой

Ctrl+C в окне 1, потом:

```sh
rm -r work
rm cat.png card.html both.png a.pdf
```

Если запускали и `restore.py`, удалите его файлы `profile` и `changed`.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `send a form with a file` | в команде нет `-F` с файлом |
| PDF получает `only PNG pictures` | ваши строки стоят ниже проверки PNG |
| в `after.py` подменилась главная | запись стоит раньше проверки, или в путь попало чужое имя |

---

## Answer / Ответ

<details>
<summary>English</summary>

The first two are accepted under your own names, the third isn't a PDF inside, and the home page is safe:

```text
pdf=<number>
pdf=<number>
only PNG pictures
<h1>Profiles: the real home page</h1>
```

The extra step, at the top of `download`. `Content-Type` says what it is, `Content-Disposition: attachment` tells the browser to save it:

```python
def download(query):
    number = query.get("pdf", "")
    path = UPLOADS / f"{number}.pdf"
    if re.fullmatch(r"[0-9a-f]{32}", number) and path.is_file():
        headers = {"Content-Type": "application/pdf", "Content-Disposition": "attachment", "X-Content-Type-Options": "nosniff"}
        return 200, headers, path.read_bytes()
```

Ask for it with `/avatar?pdf=NUMBER`.

</details>

<details>
<summary>По-русски</summary>

Первые два приняты под вашими именами, у третьего внутри не PDF, главная на месте:

```text
pdf=<number>
pdf=<number>
only PNG pictures
<h1>Profiles: the real home page</h1>
```

Дополнительный шаг, в начале `download`. `Content-Type` говорит, что это, `Content-Disposition: attachment` просит браузер сохранить файл:

```python
def download(query):
    number = query.get("pdf", "")
    path = UPLOADS / f"{number}.pdf"
    if re.fullmatch(r"[0-9a-f]{32}", number) and path.is_file():
        headers = {"Content-Type": "application/pdf", "Content-Disposition": "attachment", "X-Content-Type-Options": "nosniff"}
        return 200, headers, path.read_bytes()
```

Спрашивать так: `/avatar?pdf=НОМЕР`.

</details>
