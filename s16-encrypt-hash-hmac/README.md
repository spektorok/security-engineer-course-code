English | [Русский](#русский)

# Lesson 7. Encryption, Hash and HMAC: Which One Do You Need?

## What it is

One invoice and three different jobs: hide it (encryption), notice a change (hash), prove who made it (HMAC). You change the sum in an encrypted file without the key, and then a small bank on 127.0.0.1:8016 refuses such a file because the tag doesn't fit.

`change.py` changes four bytes of the closed file, `inbox.py` is the bank.

You need Python 3.9 or newer, `curl` and `openssl` (the one that comes with a Mac is fine). On Windows use WSL, see the [main README](../README.md#windows).

Everyone and everything here is made up. The programs listen on 127.0.0.1 only. The attacks are for learning: try them on this program, never on anyone else's site or system.

## Level 1. Repeat the lesson

Make a key, close the invoice, change the sum without the key, open it:

```sh
cd s16-encrypt-hash-hmac
openssl rand -hex -out enc.key 32
openssl enc -aes-256-ctr -pbkdf2 -in invoice.txt -out invoice.enc -pass file:enc.key
python3 change.py invoice.enc 61 0120 9120
openssl enc -d -aes-256-ctr -pbkdf2 -in invoice.enc -pass file:enc.key
```

No error, and the sum is different:

```text
invoice.enc: 4 bytes changed, the key was not needed
Invoice 1001
Pay to: DEMO-ACCOUNT-01
Amount: 9120 USD
```

Run `change.py` once: a second run puts `0120` back.

Now check that you count an HMAC the same way as the world does. This example is from GitHub's documentation:

```sh
printf "Hello, World!" | openssl dgst -sha256 -hmac "It's a Secret to Everybody"
```

The line ends with this number (the word before it depends on your `openssl`):

```text
757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17
```

## Level 2. Change one thing

A second key, for the tag: each job has its own.

```sh
openssl rand -hex -out mac.key 32
```

Window 2, same folder, the bank:

```sh
python3 inbox.py
```

Window 1. Count the tag and send the invoice:

```sh
TAG=$(openssl dgst -sha256 -hmac "$(cat mac.key)" -r invoice.txt | cut -d' ' -f1)
curl --data-binary @invoice.txt -H "X-Tag: $TAG" 127.0.0.1:8016
```

```text
200  accepted: Amount: 0120 USD
```

Now change the number in `invoice.txt` from 1001 to 1002 and send it with the old tag:

```sh
curl --data-binary @invoice.txt -H "X-Tag: $TAG" 127.0.0.1:8016
```

What will the bank say? Then count a new tag for the new file (the two commands above) and send it once more. What will it say now, and why?

## How to clean up

Press Ctrl+C in window 2, put the number 1001 back, then:

```sh
rm enc.key mac.key invoice.enc
```

## If something goes wrong

| You see | What to do |
|---|---|
| 401 for the right tag | the bank reads `mac.key` once, when it starts: restart it after you make a new key |
| another number in the GitHub example | use `printf`, not `echo`, and check the apostrophe in the secret |
| `0120` instead of `9120` | `change.py` ran twice: close the invoice again |

---

<a id="русский"></a>

# Урок 7. Шифрование, хеш и HMAC: что для чего

## Что это

Один счёт и три разные задачи: спрятать (шифрование), заметить изменение (хеш), доказать, кто сделал (HMAC). Вы меняете сумму в зашифрованном файле без ключа, а потом маленький банк на 127.0.0.1:8016 не принимает такой файл, потому что метка не подходит.

`change.py` меняет четыре байта закрытого файла, `inbox.py` это банк.

Нужны Python 3.9 или новее, `curl` и `openssl` (встроенный на Mac подойдёт). На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Все люди и данные выдуманы. Программы слушают только 127.0.0.1. Атаки учебные: пробуйте их на этой программе и никогда на чужих сайтах и системах.

## Уровень 1. Повторить показ

Сделайте ключ, закройте счёт, измените сумму без ключа, откройте:

```sh
cd s16-encrypt-hash-hmac
openssl rand -hex -out enc.key 32
openssl enc -aes-256-ctr -pbkdf2 -in invoice.txt -out invoice.enc -pass file:enc.key
python3 change.py invoice.enc 61 0120 9120
openssl enc -d -aes-256-ctr -pbkdf2 -in invoice.enc -pass file:enc.key
```

Ошибки нет, а сумма другая:

```text
invoice.enc: 4 bytes changed, the key was not needed
Invoice 1001
Pay to: DEMO-ACCOUNT-01
Amount: 9120 USD
```

Запускайте `change.py` один раз: второй вернёт `0120`.

Теперь проверьте, что вы считаете HMAC так же, как все. Этот пример из документации GitHub:

```sh
printf "Hello, World!" | openssl dgst -sha256 -hmac "It's a Secret to Everybody"
```

Строка кончается этим числом (слово перед ним зависит от вашего `openssl`):

```text
757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17
```

## Уровень 2. Изменить одно

Второй ключ, для метки: у каждого дела свой.

```sh
openssl rand -hex -out mac.key 32
```

Окно 2, та же папка, банк:

```sh
python3 inbox.py
```

Окно 1. Посчитайте метку и отправьте счёт:

```sh
TAG=$(openssl dgst -sha256 -hmac "$(cat mac.key)" -r invoice.txt | cut -d' ' -f1)
curl --data-binary @invoice.txt -H "X-Tag: $TAG" 127.0.0.1:8016
```

```text
200  accepted: Amount: 0120 USD
```

Теперь поменяйте в `invoice.txt` номер 1001 на 1002 и отправьте со старой меткой:

```sh
curl --data-binary @invoice.txt -H "X-Tag: $TAG" 127.0.0.1:8016
```

Что ответит банк? Потом посчитайте новую метку для нового файла (две команды выше) и отправьте ещё раз. Что он ответит теперь и почему?

## Как убрать за собой

Ctrl+C в окне 2, верните номер 1001, потом:

```sh
rm enc.key mac.key invoice.enc
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| 401 на верной метке | банк читает `mac.key` один раз, при запуске: перезапустите его после нового ключа |
| другое число в примере GitHub | нужен `printf`, а не `echo`, проверьте апостроф в секрете |
| `0120` вместо `9120` | `change.py` запустили дважды: закройте счёт заново |

---

## Answer / Ответ

<details>
<summary>English</summary>

200, then 401, then 200 again. The old tag doesn't fit the changed file. The third time it went through because you have the key: an HMAC proves that whoever sent it knows the key, and here that's you.

</details>

<details>
<summary>По-русски</summary>

200, потом 401, потом снова 200. Старая метка не подходит к изменённому файлу. Третий раз прошёл, потому что ключ у вас есть: HMAC доказывает, что отправитель знает ключ, а здесь это вы.

</details>
