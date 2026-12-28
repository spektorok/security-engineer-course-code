English | [Русский](#русский)

# Lesson 8. Public Keys: Encryption and Signatures on One Letter

## What it is

Olga, the accountant, pays refunds by letters. A letter closed with her public key can't be read by a stranger, but a stranger has the same public key and can write a letter of their own. Encryption hides, a signature says who wrote it.

`pay.sh` opens a letter and pays. `pay-fixed.sh` has one more line: it checks Anna's signature first. `start.sh` makes the keys and both letters, `letter.txt` is Anna's and `fake.txt` is the stranger's.

You need only `openssl`, the one that comes with a Mac is fine. No Python here. On Windows use WSL, see the [main README](../README.md#windows).

The people, the cards and the money are made up, and nothing goes out to the network. The keys are for practice, don't use them anywhere else.

## Level 1. Repeat the lesson

Make the keys and the letters, then give the stranger's letter to the old program:

```sh
cd s17-public-key
sh start.sh
sh pay.sh fake
```

The money goes to the stranger:

```text
ready: keys, letter and fake
refund sent. Pay to: CARD-STRANGER
```

The same letter and the program that checks the signature:

```sh
sh pay-fixed.sh fake
```

```text
Verification failure
```

Some versions of `openssl` write `Verification Failure`, it's the same. And Anna's letter:

```sh
sh pay-fixed.sh letter
```

```text
Verified OK
refund sent. Pay to: CARD-ANNA
```

## Level 2. Change one thing

The stranger writes "here is my new public key" in Anna's name, and Olga saves it. Swap the key and try the fixed program once more:

```sh
cp anna-public.pem anna-real.pem
cp stranger-public.pem anna-public.pem
sh pay-fixed.sh fake
```

What happens? Now compare two fingerprints: of the key Olga has, and of the key on Anna's own computer.

```sh
openssl pkey -pubin -in anna-public.pem -outform DER | openssl dgst -sha256
openssl pkey -in anna-private.pem -pubout -outform DER | openssl dgst -sha256
```

How could Olga have noticed the swap before she paid?

## How to clean up

```sh
rm *.pem *.enc *.sig open.txt errors.log
```

## If something goes wrong

| You see | What to do |
|---|---|
| no answer at all | open `errors.log`: usually there are no keys yet, run `sh start.sh` |
| `Verification failure` on Anna's letter | the swapped key is still there: `cp anna-real.pem anna-public.pem` |
| Anna's letter is refused even after that | the swap ran twice and the copy is lost: `openssl pkey -in anna-private.pem -pubout -out anna-public.pem` |
| the fingerprints are the same | the key wasn't swapped, look at the `cp` command again |

---

<a id="русский"></a>

# Урок 8. Открытый ключ: шифрование и подпись на одном письме

## Что это

Бухгалтер Ольга возвращает деньги по письмам. Письмо, закрытое её открытым ключом, чужой не прочитает, но открытый ключ есть и у чужого, и он напишет своё письмо. Шифрование прячет, а кто написал, говорит подпись.

`pay.sh` открывает письмо и платит. В `pay-fixed.sh` на одну строку больше: сначала он проверяет подпись Анны. `start.sh` делает ключи и оба письма, `letter.txt` от Анны, `fake.txt` от чужого.

Нужен только `openssl`, встроенный на Mac подойдёт. Python здесь не нужен. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Люди, карты и деньги выдуманы, в сеть ничего не уходит. Ключи учебные, больше нигде их не используйте.

## Уровень 1. Повторить показ

Сделайте ключи и письма и дайте старой программе письмо чужого:

```sh
cd s17-public-key
sh start.sh
sh pay.sh fake
```

Деньги уходят чужому:

```text
ready: keys, letter and fake
refund sent. Pay to: CARD-STRANGER
```

То же письмо и программа, которая проверяет подпись:

```sh
sh pay-fixed.sh fake
```

```text
Verification failure
```

Некоторые версии `openssl` пишут `Verification Failure`, это то же самое. А вот письмо Анны:

```sh
sh pay-fixed.sh letter
```

```text
Verified OK
refund sent. Pay to: CARD-ANNA
```

## Уровень 2. Изменить одно

Чужой пишет от имени Анны «вот мой новый открытый ключ», и Ольга его сохраняет. Подмените ключ и ещё раз запустите исправленную программу:

```sh
cp anna-public.pem anna-real.pem
cp stranger-public.pem anna-public.pem
sh pay-fixed.sh fake
```

Что произошло? Теперь сравните два отпечатка: ключа, который лежит у Ольги, и ключа на компьютере самой Анны.

```sh
openssl pkey -pubin -in anna-public.pem -outform DER | openssl dgst -sha256
openssl pkey -in anna-private.pem -pubout -outform DER | openssl dgst -sha256
```

Как Ольга могла заметить подмену до оплаты?

## Как убрать за собой

```sh
rm *.pem *.enc *.sig open.txt errors.log
```

## Если не получилось

| Что видите | Что сделать |
|---|---|
| ответа нет совсем | откройте `errors.log`: чаще всего ещё нет ключей, запустите `sh start.sh` |
| `Verification failure` на письме Анны | лежит подменённый ключ: `cp anna-real.pem anna-public.pem` |
| и после этого отказ | подмену запустили дважды, и копия пропала: `openssl pkey -in anna-private.pem -pubout -out anna-public.pem` |
| отпечатки одинаковые | ключ не подменили, посмотрите на команду `cp` ещё раз |

---

## Answer / Ответ

<details>
<summary>English</summary>

The check says `Verified OK` and the money goes to `CARD-STRANGER` again. The program honestly checked the signature, only with the wrong key. A signature is worth as much as the way you got the public key.

The two fingerprints are different. Olga calls Anna on a number she already knows, Anna reads hers from her own screen, and the swap shows. Put the real key back and repeat both checks:

```sh
cp anna-real.pem anna-public.pem
sh pay-fixed.sh letter
sh pay-fixed.sh fake
```

```text
Verified OK
refund sent. Pay to: CARD-ANNA
Verification failure
```

</details>

<details>
<summary>По-русски</summary>

Проверка говорит `Verified OK`, и деньги снова уходят на `CARD-STRANGER`. Программа честно проверила подпись, только не тем ключом. Подпись стоит ровно столько, сколько способ, которым вы получили открытый ключ.

Отпечатки разные. Ольга звонит Анне по номеру, который уже знает, Анна читает отпечаток со своего экрана, и подмена видна. Верните настоящий ключ и повторите обе проверки:

```sh
cp anna-real.pem anna-public.pem
sh pay-fixed.sh letter
sh pay-fixed.sh fake
```

```text
Verified OK
refund sent. Pay to: CARD-ANNA
Verification failure
```

</details>
