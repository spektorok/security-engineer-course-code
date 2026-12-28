English | [Русский](#русский)

# Files for the course "Security Engineer: What You Need to Know"

43 lessons about security for people who build and run things: signing in, permissions, encryption, attacks on a site, containers, AI assistants, logs and incidents. Every lesson has an exercise, and this repository has the files for it, one folder per lesson.

You start a small program on your own computer, break it the way a thief would, repair it and check that the repair works. Most lessons use the same made-up company with invoices, and the same people: Anna and Boris are clients, Olga is the accountant, Denis is the engineer.

## How to start

1. Install Python 3.9 or newer: https://www.python.org/downloads/. No libraries, the lessons use only what comes with Python.
2. Check what you have:

```sh
python3 --version
curl --version
openssl version
```

A Mac has `curl` and `openssl` already. On Linux, if something is missing, install the packages `python3`, `curl` and `openssl`. Lesson 20 needs OpenSSL 3 for the full picture. Two lessons, 32 and 33, need Docker.

3. Download this repository: the green button **Code**, then **Download ZIP**. Or `git clone`.
4. Open a terminal in the root folder of the repository, go to your lesson and follow its README.

## How a lesson folder works

- **Level 1** repeats what you saw in the video, with the answers you should get.
- **Level 2** is for you: change one thing and find out what happens.
- **How to clean up** removes everything the lesson made. Python also leaves a folder `__pycache__`, you can delete it any time. The files you changed stay changed: to start again, take the folder from the repository once more.
- **Answer** is folded at the very bottom, for both languages. Try level 2 first.

In the answers, `...` stands for lines we left out, and something like `<time>` or `<number>` is different on every computer.

If a command needs a second window, open one more terminal in the same lesson folder. A server stops with Ctrl+C.

Some lessons ask you to save an output in `my-work`. It's one folder in your home folder for the whole course, and you'll need it in the last lesson, to talk about your work at an interview:

```sh
mkdir -p ~/my-work
```

## These attacks are for learning

- Every attack here goes against a program from this repository, on your own computer, at the address 127.0.0.1. Never try them on a site, a network or an account that isn't yours. Without written permission that's a crime in most countries.
- Many files have holes on purpose. Never put them on the internet, and don't copy code from the "before" files.
- All people, companies, passwords and keys here are made up. A value like `training-only-not-real` isn't a leaked secret.
- Never put your real passwords or keys into these files.

## Lessons

### The basics

| # | Lesson | You need |
|---|---|---|
| 1 | [What a Security Engineer Does: What to Protect and What to Fix First](s01-security-engineer/) | Python, curl |
| 2 | [How a Request Works: HTTP, Headers, Cookies and Status Codes](s02-http-request/) | Python, curl |
| 3 | [Networking From Scratch: Address, Port, DNS, NAT and Firewall](s35a-network/) | Python, curl |

### Who you are

| # | Lesson | You need |
|---|---|---|
| 4 | [Authentication vs Authorization: Who You Are and What You May Do](s03-authn-authz/) | Python, curl |
| 5 | [How to Store Passwords: Hash, Salt and a Slow Hash](s04-password-storage/) | Python, openssl |
| 6 | [Sessions: What Really Happens When You Click Sign Out](s06-sessions/) | Python, curl |

### Keys and signatures

| # | Lesson | You need |
|---|---|---|
| 7 | [Encryption, Hash and HMAC: Which One Do You Need?](s16-encrypt-hash-hmac/) | Python, curl, openssl |
| 8 | [Public Keys: Encryption and Signatures on One Letter](s17-public-key/) | openssl |

### Signing in

| # | Lesson | You need |
|---|---|---|
| 9 | [MFA and Passkeys: What Stops Phishing and What Doesn't](s05-mfa-passkeys/) | Python, openssl |
| 10 | [OAuth: Give an App Access Without Giving It Your Password](s07-oauth/) | Python, curl |
| 11 | [JWT: What's Inside a Token and the Five Checks It Needs](s09-jwt/) | Python, curl, openssl |
| 12 | [OpenID Connect: What a Site Learns When You Sign In with Google](s08-openid-connect/) | Python, curl, openssl |
| 13 | [SSO, SAML and SCIM: Why Someone Who Left Is Still Signed In](s10-sso/) | Python, curl, openssl |

### What you may do

| # | Lesson | You need |
|---|---|---|
| 14 | [RBAC and ABAC: Why a Doctor Can Open Someone Else's Patient](s11-access-models/) | Python, curl |
| 15 | [Least Privilege: Cut Extra Rights Without Breaking Anything](s12-least-privilege/) | Python, curl |
| 16 | [A Key Got Into Git: What to Do in the First Hour](s15-secrets/) | Python, git |
| 17 | [A New Cloud: The First Ten Access Settings](s14-cloud-iam/) | Python |
| 18 | [Zero Trust: Stop Trusting the Network](s13-zero-trust/) | Python, curl |

### A protected connection

| # | Lesson | You need |
|---|---|---|
| 19 | [Certificate Has Expired: What Happens and How to Fix It](s19-certificates-pki/) | Python, curl, openssl |
| 20 | [What Happens When You Open HTTPS: TLS and mTLS Step by Step](s18-tls/) | Python, openssl |

### Attacks on a site

| # | Lesson | You need |
|---|---|---|
| 21 | [IDOR: How Someone Else's Invoice Opens by Its Number](s25-idor/) | Python |
| 22 | [SQL Injection: How One Quote Mark Opens a Whole Database](s20-sql-injection/) | Python |
| 23 | [XSS: Someone Else's Code on Your Page](s21-xss/) | Python, a browser |
| 24 | [CSRF: One Click on Their Page Sent Your Money](s22-csrf/) | Python, a browser |
| 25 | [The CORS Error: What You Open When You Fix It](s23-cors/) | Python, a browser |
| 26 | [SSRF: Your Server Goes Wherever a Stranger Says](s24-ssrf/) | Python |
| 27 | [File Uploads: How a Picture's Name Becomes a Command](s26-commands-files/) | Python, curl |
| 28 | [Nobody Hacked Anything: Security Misconfiguration](s39-misconfiguration/) | Python |

### Code and delivery

| # | Lesson | You need |
|---|---|---|
| 29 | [Threat Modeling: Find the Hole Before the First Line of Code](s31-threat-modeling/) | Python, curl |
| 30 | [Supply Chain Attack: Someone Else's Code in Your Program](s27-supply-chain/) | Python, venv |
| 31 | [CI/CD: The Checks Between Your Code and the Website](s28-cicd/) | Python |
| 32 | [Inside a Container That Runs as Root](s29a-container/) | Docker |
| 33 | [Kubernetes: One Pod Broken Into, the Whole Database Stolen](s29b-kubernetes/) | Docker, kubectl, kind |
| 34 | [Prompt Injection: When an Email Gives the Orders](s30a-prompt-injection/) | Python |
| 35 | [AI Agent Rights: What It May Do Without You](s30b-agent-rights/) | Python |

### The work

| # | Lesson | You need |
|---|---|---|
| 36 | [Forty Yeses: How to Prove Security to a Client](s37-risk-soc2-iso/) | Python |
| 37 | [Vulnerabilities: 300 Findings, and Time to Fix Ten](s34-vulnerabilities/) | Python |
| 38 | [Security logs: what to write, what to never write, how long to keep it](s32a-journal/) | Python, curl |
| 39 | [Detection rules: who they wake for nothing and who they miss](s32b-detection-rule/) | Python |
| 40 | [An infected laptop: EDR, ransomware, and backups that survive](s38-infected-laptop/) | Python |
| 41 | [Incident Response: The First Hours. Shut Down or Cut Off?](s33-first-hours/) | Python |
| 42 | [One Hacked Laptop: How Far Can It Reach?](s35b-one-laptop/) | Python |
| 43 | [The Interview: One Problem, 45 Minutes](s36-interview-45/) | Python |

The commands were run on a Mac in December 2026, with Python 3.9 and 3.15. For lessons 32 and 33 we compared the answers with the recording of the video. On Windows we didn't run them.

<a id="windows"></a>

## Windows

The commands are for macOS and Linux. The easiest way on Windows is WSL, a real Linux inside Windows ([documentation](https://learn.microsoft.com/windows/wsl/install)).

1. Right-click PowerShell, choose "Run as administrator" and type `wsl --install`.
2. Restart the computer and open Ubuntu from the Start menu. Think of a name and a password. Nothing appears while you type the password, that's normal.
3. Check the three versions from "How to start" in the Ubuntu window. If the answer is `command not found`, install the missing package: `python3`, `curl` or `openssl`.
4. Type `explorer.exe .` with the dot at the end. The Linux folder opens in Explorer, drag the repository into it.

Run the server and the commands in Ubuntu, both of them. In an ordinary Windows browser write `localhost` instead of `127.0.0.1`.

Without WSL, in PowerShell: write `python` instead of `python3`, `curl.exe` instead of `curl`, `findstr` instead of `grep`, `type` instead of `cat`. Lessons with `openssl` won't work completely this way.

## License

MIT, see [LICENSE](LICENSE). Take the code and use it anywhere.

This is an independent course. It isn't affiliated with the companies and products it mentions, their names are their trademarks. It isn't legal advice either.

---

<a id="русский"></a>

# Файлы к курсу «Security Engineer: что нужно знать»

43 урока о безопасности для тех, кто сам что-то строит и держит в работе: вход, права, шифрование, атаки на сайт, контейнеры, AI-помощники, журналы и инциденты. В каждом уроке есть задание, и здесь лежат файлы для него, по папке на урок.

Вы запускаете маленькую программу на своём компьютере, ломаете её так, как это сделал бы вор, чините и проверяете, что починка работает. В большинстве уроков одна и та же выдуманная компания со счетами и одни и те же люди: Анна и Борис клиенты, Ольга бухгалтер, Денис инженер.

## С чего начать

1. Поставьте Python 3.9 или новее: https://www.python.org/downloads/. Библиотеки не нужны, хватает того, что идёт с Python.
2. Проверьте, что у вас есть:

```sh
python3 --version
curl --version
openssl version
```

На Mac `curl` и `openssl` уже есть. На Linux, если чего-то не хватает, поставьте пакеты `python3`, `curl` и `openssl`. Для урока 20 лучше OpenSSL 3. Для двух уроков, 32 и 33, нужен Docker.

3. Скачайте репозиторий: зелёная кнопка **Code**, потом **Download ZIP**. Или `git clone`.
4. Откройте терминал в корневой папке репозитория, перейдите в папку урока и идите по её README.

## Как устроена папка урока

- **Уровень 1** повторяет то, что вы видели в ролике, с ответами, которые должны получиться.
- **Уровень 2** для вас: измените одно и узнайте, что будет.
- **Как убрать за собой** удаляет всё, что сделал урок. Python ещё оставляет папку `__pycache__`, её можно удалить в любой момент. Файлы, которые вы поправили, так и останутся: чтобы начать сначала, возьмите папку из репозитория ещё раз.
- **Ответ** свёрнут в самом низу, для обоих языков. Сначала попробуйте уровень 2 сами.

В ответах `...` это строки, которые мы пропустили, а `<time>` или `<number>` на каждом компьютере свои.

Если нужно второе окно, откройте ещё один терминал в той же папке урока. Сервер останавливается через Ctrl+C.

Некоторые уроки просят сохранить вывод в `my-work`. Это одна папка на весь курс в вашей домашней папке. Она пригодится в последнем уроке, чтобы рассказать о своей работе на собеседовании:

```sh
mkdir -p ~/my-work
```

## Атаки здесь учебные

- Каждая атака идёт против программы из этого репозитория, на вашем компьютере, по адресу 127.0.0.1. Никогда не пробуйте их на чужом сайте, в чужой сети или с чужой учётной записью. Без письменного разрешения это преступление почти в любой стране.
- Во многих файлах дыры оставлены нарочно. Не выкладывайте их в интернет и не копируйте код из файлов «до».
- Все люди, компании, пароли и ключи выдуманы. Значение вроде `training-only-not-real` это не утёкший секрет.
- Не вписывайте в эти файлы свои настоящие пароли и ключи.

## Уроки

### Основа

| № | Урок | Что нужно |
|---|---|---|
| 1 | [Что делает security engineer: что бережём, от кого и что чинить первым](s01-security-engineer/) | Python, curl |
| 2 | [Как устроен запрос: HTTP, заголовки, cookie и коды ответа](s02-http-request/) | Python, curl |
| 3 | [Сеть с нуля: адрес, порт, DNS, NAT и firewall](s35a-network/) | Python, curl |

### Кто вы

| № | Урок | Что нужно |
|---|---|---|
| 4 | [Аутентификация и авторизация: кто вы и что вам можно](s03-authn-authz/) | Python, curl |
| 5 | [Как хранить пароли: хеш, соль и медленный хеш](s04-password-storage/) | Python, openssl |
| 6 | [Сессии: что происходит, когда вы нажали «Выйти»](s06-sessions/) | Python, curl |

### Ключи и подпись

| № | Урок | Что нужно |
|---|---|---|
| 7 | [Шифрование, хеш и HMAC: что для чего](s16-encrypt-hash-hmac/) | Python, curl, openssl |
| 8 | [Открытый ключ: шифрование и подпись на одном письме](s17-public-key/) | openssl |

### Вход

| № | Урок | Что нужно |
|---|---|---|
| 9 | [MFA и passkey: что остановит фишинг, а что нет](s05-mfa-passkeys/) | Python, openssl |
| 10 | [OAuth: как дать программе доступ и не отдать пароль](s07-oauth/) | Python, curl |
| 11 | [JWT: что внутри токена и какие пять проверок нужны](s09-jwt/) | Python, curl, openssl |
| 12 | [OpenID Connect: что сайт узнаёт от кнопки «Войти через Google»](s08-openid-connect/) | Python, curl, openssl |
| 13 | [SSO, SAML и SCIM: почему уволенный сотрудник всё ещё внутри](s10-sso/) | Python, curl, openssl |

### Что вам можно

| № | Урок | Что нужно |
|---|---|---|
| 14 | [RBAC и ABAC: почему врач видит карту чужого пациента](s11-access-models/) | Python, curl |
| 15 | [Минимум прав: убрать лишнее и ничего не сломать](s12-least-privilege/) | Python, curl |
| 16 | [Ключ попал в Git: что делать в первый час](s15-secrets/) | Python, git |
| 17 | [Новое облако: первые десять настроек доступа](s14-cloud-iam/) | Python |
| 18 | [Zero Trust: не верить сети](s13-zero-trust/) | Python, curl |

### Защищённое соединение

| № | Урок | Что нужно |
|---|---|---|
| 19 | [Сертификат просрочен: что происходит и как чинить](s19-certificates-pki/) | Python, curl, openssl |
| 20 | [Что происходит, пока открывается HTTPS: TLS и mTLS по шагам](s18-tls/) | Python, openssl |

### Атаки на сайт

| № | Урок | Что нужно |
|---|---|---|
| 21 | [IDOR: как чужой счёт открывают по номеру](s25-idor/) | Python |
| 22 | [SQL injection: как одна кавычка открывает всю базу](s20-sql-injection/) | Python |
| 23 | [XSS: чужой код на вашей странице](s21-xss/) | Python, браузер |
| 24 | [CSRF: чужая кнопка отправила ваши деньги](s22-csrf/) | Python, браузер |
| 25 | [Ошибка CORS: что вы открываете, когда её чините](s23-cors/) | Python, браузер |
| 26 | [SSRF: сервер идёт туда, куда сказал чужой](s24-ssrf/) | Python |
| 27 | [Загрузка файлов: как имя картинки становится командой](s26-commands-files/) | Python, curl |
| 28 | [Ничего не взламывали: неверная настройка](s39-misconfiguration/) | Python |

### Код и поставка

| № | Урок | Что нужно |
|---|---|---|
| 29 | [Threat modeling: найти дыру до первой строки кода](s31-threat-modeling/) | Python, curl |
| 30 | [Атака на цепочку поставок: чужой код в вашей программе](s27-supply-chain/) | Python, venv |
| 31 | [CI/CD: проверки между кодом и сайтом](s28-cicd/) | Python |
| 32 | [Контейнер от root: что вор увидит изнутри](s29a-container/) | Docker |
| 33 | [Kubernetes: взломали один под, унесли базу](s29b-kubernetes/) | Docker, kubectl, kind |
| 34 | [Prompt injection: письмо командует AI-помощником](s30a-prompt-injection/) | Python |
| 35 | [Права AI-помощника: что ему можно без человека](s30b-agent-rights/) | Python |

### Работа

| № | Урок | Что нужно |
|---|---|---|
| 36 | [Сорок раз «да»: как доказать безопасность клиенту](s37-risk-soc2-iso/) | Python |
| 37 | [Уязвимости: 300 находок, а чинить можно десять](s34-vulnerabilities/) | Python |
| 38 | [Журнал событий: что писать, чего не писать никогда и сколько хранить](s32a-journal/) | Python, curl |
| 39 | [Правило обнаружения: кого оно будит зря и кого пропускает](s32b-detection-rule/) | Python |
| 40 | [Заражён ноутбук: EDR, шифровальщик и копии, которые выживут](s38-infected-laptop/) | Python |
| 41 | [Инцидент: первые часы. Выключить сервер или отрезать вора](s33-first-hours/) | Python |
| 42 | [Взломан один ноутбук: докуда он дойдёт](s35b-one-laptop/) | Python |
| 43 | [Собеседование: задача на 45 минут](s36-interview-45/) | Python |

Команды запускались на Mac в декабре 2026 года, с Python 3.9 и 3.15. В уроках 32 и 33 ответы сверены с записью ролика. На Windows мы их не запускали.

<a id="windows-ru"></a>

## Windows

Команды написаны для macOS и Linux. На Windows проще всего WSL, это настоящий Linux внутри Windows ([документация](https://learn.microsoft.com/windows/wsl/install)).

1. Нажмите правой кнопкой на PowerShell, выберите «Запуск от имени администратора» и введите `wsl --install`.
2. Перезагрузите компьютер и откройте Ubuntu в меню «Пуск». Придумайте имя и пароль. Пока вы вводите пароль, на экране ничего не появляется, это нормально.
3. Проверьте в окне Ubuntu три версии из раздела «С чего начать». Если ответ `command not found`, поставьте недостающий пакет: `python3`, `curl` или `openssl`.
4. Введите `explorer.exe .` с точкой в конце. Папка Linux откроется в Проводнике, перетащите туда репозиторий.

Сервер и команды запускайте оба в Ubuntu. В обычном браузере Windows вместо `127.0.0.1` пишите `localhost`.

Без WSL, в PowerShell: `python` вместо `python3`, `curl.exe` вместо `curl`, `findstr` вместо `grep`, `type` вместо `cat`. Уроки, где нужна программа `openssl`, целиком так не повторить.

## Лицензия

MIT, текст в файле [LICENSE](LICENSE). Берите код и используйте где угодно.

Это независимый курс. Он не связан с компаниями и продуктами, которые в нём названы, их названия это их товарные знаки. И это не юридический совет.
