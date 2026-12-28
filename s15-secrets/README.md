English | [Русский](#русский)

# Lesson 16. A Key Got Into Git: What to Do in the First Hour

## What it is

A payment key got into Git. Deleting the line doesn't help, the key stays in the history. You change the key in four moves without stopping the service: make a new one, switch over, see who still uses the old one, turn the old one off. Then you put a check in front of the next commit.

`pay.py` is a pretend payment service, `refund.py` is the invoice service (or a stranger with an old key), `find_secrets.py` is a check for your laptop, `server_check.py` is the same check for the server.

You need Python 3.9 or newer and `git`, nothing else. On Windows use WSL, see the [main README](../README.md#windows).

The company, the money and the keys are made up. The `demopay_...` keys are made on your computer and open nothing but this service on 127.0.0.1. Never try a key you found somewhere: tell its owner.

## Level 1. Repeat the lesson

Window 1. Make the first key and start the payment service:

```sh
cd s15-secrets
python3 pay.py new | tee pay.key
python3 pay.py
```

Window 2, same folder. The service returns money to Anna, and a stranger who has the same key returns it to themselves:

```sh
python3 refund.py
cp pay.key old.key
python3 refund.py old.key
```

```text
invoices: 200  refund sent, 120 USD, to anna
stranger: 200  refund sent, 120 USD, to stranger
```

Moves one to three: a new key, the service takes it, and a look at who comes with which key:

```sh
python3 pay.py new | tee pay.key
python3 refund.py
python3 refund.py old.key
python3 pay.py list
```

Both keys still work, nothing has stopped:

```text
invoices: 200  refund sent, 120 USD, to anna
stranger: 200  refund sent, 120 USD, to stranger
K1  on   last used by: stranger at <time>, invoices at <time>
K2  on   last used by: invoices at <time>
```

Only the stranger is left on `K1`. The fourth move:

```sh
python3 pay.py off K1
python3 refund.py old.key
python3 refund.py
```

```text
K1 is off
stranger: 401  this key does not work
invoices: 200  refund sent, 120 USD, to anna
```

## Level 2. Change one thing

Put the check into a new practice repository and try to commit a key:

```sh
git init -q -b main invoices
git -C invoices config user.name demo
git -C invoices config user.email demo@example.test
cp find_secrets.py invoices/.git/hooks/pre-commit
chmod +x invoices/.git/hooks/pre-commit
cp pay.key invoices/test.py
git -C invoices add test.py
git -C invoices commit -m test
```

```text
commit stopped, there is a key in it:
  test.py: payment key (demo)
```

Now teach it one more kind of key: `testkey_` and eight digits. Which line do you add, and to which file? The commit below has to be stopped:

```sh
echo 'KEY = "testkey_12345678"' > invoices/test.py
git -C invoices add test.py
git -C invoices commit -m test
```

If it went through, your line isn't there yet: add it, change one digit in the key and commit again.

## How to clean up

Press Ctrl+C in window 1, then:

```sh
rm keys.json pay.log pay.key old.key
rm -rf invoices
```

## If something goes wrong

| You see | What to do |
|---|---|
| `Connection refused` | the payment service isn't running in window 1 |
| `K3` instead of `K1` | keys from the last time are still here: clean up and start again |
| the check says nothing | it reads only what has been through `git add` |

---

<a id="русский"></a>

# Урок 16. Ключ попал в Git: что делать в первый час

## Что это

Платёжный ключ попал в Git. Стереть строку не помогает, ключ остаётся в истории. Вы меняете ключ в четыре хода, не останавливая сервис: сделать новый, перейти на него, посмотреть, кто ещё ходит со старым, выключить старый. Потом ставите проверку перед следующим commit.

`pay.py` это учебная платёжная служба, `refund.py` это сервис счетов (или чужой со старым ключом), `find_secrets.py` проверка для ноутбука, `server_check.py` та же проверка для сервера.

Нужны Python 3.9 или новее и `git`, больше ничего. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Компания, деньги и ключи выдуманы. Ключи `demopay_...` делаются на вашем компьютере и открывают только эту службу на 127.0.0.1. Найденный где-то ключ никогда не пробуйте: сообщите владельцу.

## Уровень 1. Повторить показ

Окно 1. Сделайте первый ключ и запустите платёжную службу:

```sh
cd s15-secrets
python3 pay.py new | tee pay.key
python3 pay.py
```

Окно 2, та же папка. Сервис возвращает деньги Анне, а чужой с тем же ключом возвращает их себе:

```sh
python3 refund.py
cp pay.key old.key
python3 refund.py old.key
```

```text
invoices: 200  refund sent, 120 USD, to anna
stranger: 200  refund sent, 120 USD, to stranger
```

Ходы с первого по третий: новый ключ, сервис переходит на него, и смотрим, кто с каким ключом приходит:

```sh
python3 pay.py new | tee pay.key
python3 refund.py
python3 refund.py old.key
python3 pay.py list
```

Работают оба ключа, ничего не остановилось:

```text
invoices: 200  refund sent, 120 USD, to anna
stranger: 200  refund sent, 120 USD, to stranger
K1  on   last used by: stranger at <time>, invoices at <time>
K2  on   last used by: invoices at <time>
```

На `K1` остался только чужой. Четвёртый ход:

```sh
python3 pay.py off K1
python3 refund.py old.key
python3 refund.py
```

```text
K1 is off
stranger: 401  this key does not work
invoices: 200  refund sent, 120 USD, to anna
```

## Уровень 2. Изменить одно

Поставьте проверку в новую учебную папку Git и попробуйте сохранить ключ:

```sh
git init -q -b main invoices
git -C invoices config user.name demo
git -C invoices config user.email demo@example.test
cp find_secrets.py invoices/.git/hooks/pre-commit
chmod +x invoices/.git/hooks/pre-commit
cp pay.key invoices/test.py
git -C invoices add test.py
git -C invoices commit -m test
```

```text
commit stopped, there is a key in it:
  test.py: payment key (demo)
```

Теперь научите её ещё одному виду ключа: `testkey_` и восемь цифр. Какую строку вы добавите и в какой файл? Этот commit должен остановиться:

```sh
echo 'KEY = "testkey_12345678"' > invoices/test.py
git -C invoices add test.py
git -C invoices commit -m test
```

Если он прошёл, вашей строки там ещё нет: добавьте её, поменяйте в ключе одну цифру и сделайте commit снова.

## Как убрать за собой

Ctrl+C в окне 1, потом:

```sh
rm keys.json pay.log pay.key old.key
rm -rf invoices
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Connection refused` | в окне 1 не запущена платёжная служба |
| `K3` вместо `K1` | остались ключи с прошлого раза: уберите за собой и начните заново |
| проверка молчит | она читает только то, что прошло `git add` |

---

## Answer / Ответ

<details>
<summary>English</summary>

Add this line to `PATTERNS` in `invoices/.git/hooks/pre-commit`. That's the copy Git runs, not `find_secrets.py` in the lesson folder:

```python
    "my test key": r"testkey_[0-9]{8}",
```

```text
commit stopped, there is a key in it:
  test.py: my test key
```

A file without such a line is saved as usual. And `git commit --no-verify` skips the check on a laptop, so the second one, `server_check.py`, stands on the server.

If you find a key in your own real code, change the key. Deleting the line isn't enough.

</details>

<details>
<summary>По-русски</summary>

Добавьте эту строку в `PATTERNS` в файле `invoices/.git/hooks/pre-commit`. Git запускает именно эту копию, а не `find_secrets.py` в папке урока:

```python
    "my test key": r"testkey_[0-9]{8}",
```

```text
commit stopped, there is a key in it:
  test.py: my test key
```

Файл без такой строки сохраняется как обычно. А `git commit --no-verify` проверку на ноутбуке обходит, поэтому вторая, `server_check.py`, стоит на сервере.

Нашли ключ в своём настоящем коде, меняйте ключ. Удалить строку мало.

</details>
