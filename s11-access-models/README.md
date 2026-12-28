English | [Русский](#русский)

# Lesson 14. RBAC and ABAC: Why a Doctor Can Open Someone Else's Patient

## What it is

A clinic with doctors, a front desk and an accountant. When only the job decides (RBAC), any doctor opens any patient's card. The second version also looks at where the doctor is on duty right now (ABAC), and there is a separate door for emergencies that wakes the head doctor.

`clinic.py` is the clinic, `clock.txt` is its clock, `schedule.txt` is who is on duty. Both files are read on every request. `ask.sh` sends a request as a given person, `table.py` prints who opens what, `roles.py` counts how many roles you'd need if a role were the only tool.

You need Python 3.9 or newer and `curl`, nothing else to install. On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Window 1, the job decides:

```sh
cd s11-access-models
python3 clinic.py
```

Window 2, same folder. The table, and then Gleb, a doctor from another ward:

```sh
python3 table.py
sh ask.sh 8085 gleb anna/card
```

Gleb opens the card of a patient who isn't his:

```text
                     card  visit  invoice   of Anna
vera  doctor         200   403    403
rita  front desk     403   200    403
olga  accountant     403   403    200
200  Anna: heart, second week
```

Window 3, same folder, the job and the ward on duty:

```sh
python3 clinic.py --fixed
```

Window 2. The clinic's clock says 11:00, Vera is on duty in therapy:

```sh
sh ask.sh 8087 vera anna/card
sh ask.sh 8087 gleb anna/card
```

```text
200  Anna: heart, second week
403  gleb is not on duty in therapy now
```

At night Gleb covers therapy. Move the clock and ask again:

```sh
echo 23:00 > clock.txt
sh ask.sh 8087 gleb anna/card
```

```text
200  Anna: heart, second week
```

In the morning the right is gone by itself. In an emergency there's a door that asks for a reason:

```sh
echo 09:00 > clock.txt
sh ask.sh 8087 gleb anna/emergency 'reason=fell in the corridor of surgery'
```

```text
200  Anna: heart, second week
```

The card opened, and window 3 shows who will hear about it:

```text
!!!  EMERGENCY  gleb opened the card of anna: fell in the corridor of surgery. Sent to the head doctor.
```

## Level 2. Change one thing

Restart window 3 first (Ctrl+C and the same command): the emergency access lives for an hour. The clock stays at 09:00.

Change the schedule, not the program: in the first line of `schedule.txt` write `gleb` instead of `vera`. Before you ask, write down on paper what each of the three requests will answer:

```sh
sh ask.sh 8087 gleb anna/card
sh ask.sh 8087 vera anna/card
sh ask.sh 8087 gleb boris/card
```

Why does the third one answer the way it does? Gleb is still in the schedule of surgery.

## How to clean up

Press Ctrl+C in windows 1 and 3, put `vera` back into the first line of `schedule.txt` and the time back into the clock:

```sh
echo 11:00 > clock.txt
```

## If something goes wrong

| You see | What to do |
|---|---|
| Gleb always gets `200` | the emergency access is still alive: restart window 3 |
| `403  doctor may not open visit` | that's another page, the card is `anna/card` |
| `401  who are you?` | a typo in the name: vera, gleb, rita, olga, anna, boris |

---

<a id="русский"></a>

# Урок 14. RBAC и ABAC: почему врач видит карту чужого пациента

## Что это

Клиника: врачи, регистратура, бухгалтер. Когда решает только должность (RBAC), любой врач открывает карту любого пациента. Вторая версия смотрит ещё и на то, где врач дежурит прямо сейчас (ABAC), а для аварий есть отдельная дверь, о которой сразу узнаёт главный врач.

`clinic.py` это клиника, `clock.txt` её часы, `schedule.txt` кто дежурит. Оба файла читаются при каждом запросе. `ask.sh` отправляет запрос от имени человека, `table.py` печатает, кто что открывает, `roles.py` считает, сколько ролей понадобится, если кроме ролей ничего нет.

Нужны Python 3.9 или новее и `curl`, больше ставить ничего не надо. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Окно 1, решает должность:

```sh
cd s11-access-models
python3 clinic.py
```

Окно 2, та же папка. Таблица, а потом Глеб, врач из другого отделения:

```sh
python3 table.py
sh ask.sh 8085 gleb anna/card
```

Глеб открывает карту пациента, который не его:

```text
                     card  visit  invoice   of Anna
vera  doctor         200   403    403
rita  front desk     403   200    403
olga  accountant     403   403    200
200  Anna: heart, second week
```

Окно 3, та же папка, должность и дежурство:

```sh
python3 clinic.py --fixed
```

Окно 2. На часах клиники 11:00, в терапии дежурит Вера:

```sh
sh ask.sh 8087 vera anna/card
sh ask.sh 8087 gleb anna/card
```

```text
200  Anna: heart, second week
403  gleb is not on duty in therapy now
```

Ночью терапию ведёт Глеб. Переведите часы и спросите снова:

```sh
echo 23:00 > clock.txt
sh ask.sh 8087 gleb anna/card
```

```text
200  Anna: heart, second week
```

Утром право исчезает само. На случай аварии есть дверь, которая спрашивает причину:

```sh
echo 09:00 > clock.txt
sh ask.sh 8087 gleb anna/emergency 'reason=fell in the corridor of surgery'
```

```text
200  Anna: heart, second week
```

Карта открылась, а в окне 3 видно, кто об этом узнает:

```text
!!!  EMERGENCY  gleb opened the card of anna: fell in the corridor of surgery. Sent to the head doctor.
```

## Уровень 2. Изменить одно

Сначала перезапустите окно 3 (Ctrl+C и та же команда): аварийный доступ живёт час. Часы остаются на 09:00.

Поменяйте расписание, а не программу: в первой строке `schedule.txt` вместо `vera` напишите `gleb`. До запроса запишите на бумаге, что ответит каждая из трёх команд:

```sh
sh ask.sh 8087 gleb anna/card
sh ask.sh 8087 vera anna/card
sh ask.sh 8087 gleb boris/card
```

Почему третья отвечает именно так? В расписании хирургии Глеб остался.

## Как убрать за собой

Ctrl+C в окнах 1 и 3, верните `vera` в первую строку `schedule.txt`, а часам прежнее время:

```sh
echo 11:00 > clock.txt
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| Глебу всё время `200` | жив аварийный доступ: перезапустите окно 3 |
| `403  doctor may not open visit` | спросили не ту страницу, карта это `anna/card` |
| `401  who are you?` | опечатка в имени: vera, gleb, rita, olga, anna, boris |

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
200  Anna: heart, second week
403  vera is not on duty in therapy now
403  gleb is not on duty in surgery now
```

You didn't touch or restart the program. The third answer is a mistake in the data, not in the rule: Gleb is now written down in two places at the same time, and the program takes the first line that fits.

</details>

<details>
<summary>По-русски</summary>

```text
200  Anna: heart, second week
403  vera is not on duty in therapy now
403  gleb is not on duty in surgery now
```

Программу вы не трогали и не перезапускали. Третий ответ это ошибка в данных, а не в правиле: Глеб записан в двух местах сразу, а программа берёт первую подходящую строку.

</details>
