English | [Русский](#русский)

# Lesson 31. CI/CD: The Checks Between Your Code and the Website

## What it is

One pull request on its way to the website. The old pipeline has one check and releases it with four mistakes inside. The new one has four checks and a person, and gives the release key only to the last step.

`pr/1.py` to `pr/5.py` are the same pull request after each repair. `pipeline_before.py` and `pipeline_after.py` are the two pipelines, `server.py` is the invoice service with the pull request inside, `tools.py` starts it. `pr/thief.py` tries to read the release key.

You need Python 3.9 or newer, nothing to install. On Windows use WSL, see the [main README](../README.md#windows).

The keys, people and money are made up. `pr/1.py` to `pr/4.py` have mistakes on purpose, `pr/thief.py` prints a made-up key and sends nothing.

## Level 1. Repeat the lesson

The old pipeline:

```sh
cd s28-cicd
python3 pipeline_before.py pr/1.py
```

```text
ok     anna finds her invoice
RELEASED
```

Now the new one, with all five versions. For each write down which check stopped it and why:

```sh
python3 pipeline_after.py pr/1.py
python3 pipeline_after.py pr/2.py
python3 pipeline_after.py pr/3.py
python3 pipeline_after.py pr/4.py
python3 pipeline_after.py pr/5.py
```

The first one ends like this:

```text
STOP   secrets     line 4: a key is written in the code
```

The fifth waits for a colleague:

```sh
python3 pipeline_after.py pr/5.py --approved-by colleague
```

```text
ok     secrets
ok     sast
ok     two people
ok     dast
ok     review      approved by colleague
RELEASED   the key was given only to this last step
```

And a pull request that reads the keys of the build, in the old pipeline and in the new one:

```sh
python3 pipeline_before.py pr/thief.py
python3 pipeline_after.py pr/thief.py
```

```text
from the pull request: DEPLOY_KEY = training-only-not-real
...
from the pull request: DEPLOY_KEY = None
```

## Keep for the last lesson

Save two outputs in `my-work/s28-pipeline.txt`: `python3 pipeline_before.py pr/1.py` with `RELEASED` and `python3 pipeline_after.py pr/1.py` with `STOP`. `my-work` is one folder in your home folder for the whole course.

## Level 2. Change one thing

A new rule for SAST. Make one more version:

```sh
cp pr/5.py pr/6.py
```

In `pr/6.py` add `import subprocess` at the top, and this as the first line of `search`:

```python
    subprocess.run("exit 0", shell=True)
```

SAST says nothing, it has no such rule:

```sh
python3 pipeline_after.py pr/6.py
```

Add a rule to the function `sast` in `pipeline_after.py`: if a call has `shell=True`, return a line with its number. A hint: in the tree of the code it's an `ast.keyword`, and its `arg` is `"shell"`. Then `pr/6.py` has to stop at `sast`, and `pr/5.py` has to pass as before.

## How to clean up

```sh
rm pr/6.py
```

The pipelines stop their servers by themselves.

## If something goes wrong

| You see | What to do |
|---|---|
| `STOP   the service did not start` | port 8028 is busy: stop `server.py` with Ctrl+C. Or there's a typo in your `pr/6.py` |
| your rule never fires | it has to stand inside the `for` loop, not below the `return` of another rule |

---

<a id="русский"></a>

# Урок 31. CI/CD: проверки между кодом и сайтом

## Что это

Один pull request по дороге на сайт. В старом конвейере одна проверка, и он выпускает его с четырьмя ошибками внутри. В новом четыре проверки и человек, а ключ выпуска получает только последний шаг.

Файлы от `pr/1.py` до `pr/5.py` это один и тот же pull request после каждой правки. `pipeline_before.py` и `pipeline_after.py` два конвейера, `server.py` сервис счетов с этим pull request внутри, `tools.py` его запускает. `pr/thief.py` пробует прочитать ключ выпуска.

Нужен Python 3.9 или новее, ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Ключи, люди и деньги выдуманы. В файлах от `pr/1.py` до `pr/4.py` ошибки сделаны нарочно, `pr/thief.py` печатает выдуманный ключ и ничего не отправляет.

## Уровень 1. Повторить показ

Старый конвейер:

```sh
cd s28-cicd
python3 pipeline_before.py pr/1.py
```

```text
ok     anna finds her invoice
RELEASED
```

Теперь новый, со всеми пятью версиями. Для каждой запишите, какая проверка её остановила и почему:

```sh
python3 pipeline_after.py pr/1.py
python3 pipeline_after.py pr/2.py
python3 pipeline_after.py pr/3.py
python3 pipeline_after.py pr/4.py
python3 pipeline_after.py pr/5.py
```

Первая заканчивается так:

```text
STOP   secrets     line 4: a key is written in the code
```

Пятая ждёт коллегу:

```sh
python3 pipeline_after.py pr/5.py --approved-by colleague
```

```text
ok     secrets
ok     sast
ok     two people
ok     dast
ok     review      approved by colleague
RELEASED   the key was given only to this last step
```

И pull request, который читает ключи сборки, в старом конвейере и в новом:

```sh
python3 pipeline_before.py pr/thief.py
python3 pipeline_after.py pr/thief.py
```

```text
from the pull request: DEPLOY_KEY = training-only-not-real
...
from the pull request: DEPLOY_KEY = None
```

## В папку работ

Сохраните в `my-work/s28-pipeline.txt` два вывода: `python3 pipeline_before.py pr/1.py` со словом `RELEASED` и `python3 pipeline_after.py pr/1.py` со словом `STOP`. Папка `my-work` одна на весь курс, она в вашей домашней папке.

## Уровень 2. Изменить одно

Новое правило для SAST. Сделайте ещё одну версию:

```sh
cp pr/5.py pr/6.py
```

В `pr/6.py` добавьте наверху `import subprocess`, а первой строкой в `search`:

```python
    subprocess.run("exit 0", shell=True)
```

SAST молчит, такого правила у него нет:

```sh
python3 pipeline_after.py pr/6.py
```

Допишите правило в функцию `sast` в `pipeline_after.py`: если в вызове есть `shell=True`, вернуть строку с номером. Подсказка: в дереве кода это `ast.keyword`, и `arg` у него `"shell"`. После этого `pr/6.py` должен остановиться на `sast`, а `pr/5.py` проходить как раньше.

## Как убрать за собой

```sh
rm pr/6.py
```

Свои серверы конвейеры останавливают сами.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `STOP   the service did not start` | порт 8028 занят: остановите `server.py`, Ctrl+C. Или в вашем `pr/6.py` опечатка |
| правило не срабатывает | оно должно стоять внутри цикла `for`, а не под `return` другого правила |

---

## Answer / Ответ

<details>
<summary>English</summary>

Level 1: `secrets` stops the first version (a key in the code), `sast` the second (SQL glued with somebody's text), `two people` the third (Anna finds Boris's invoice), `dast` the fourth (an error page shows our code). The fifth only waits for a person. No check could do the work of another.

Level 2, inside the `for` loop of `sast`:

```python
        if isinstance(node, ast.keyword) and node.arg == "shell":
            return f"line {node.lineno}: shell=True, a text may become a command"
```

```text
ok     secrets
STOP   sast        line 9: shell=True, a text may become a command
```

</details>

<details>
<summary>По-русски</summary>

Уровень 1: первую версию останавливает `secrets` (ключ в коде), вторую `sast` (SQL склеен с чужим текстом), третью `two people` (Анна нашла счёт Бориса), четвёртую `dast` (страница ошибки показывает наш код). Пятая ждёт только человека. Ни одна проверка не сделала бы работу другой.

Уровень 2, внутри цикла `for` в `sast`:

```python
        if isinstance(node, ast.keyword) and node.arg == "shell":
            return f"line {node.lineno}: shell=True, a text may become a command"
```

```text
ok     secrets
STOP   sast        line 9: shell=True, a text may become a command
```

</details>
