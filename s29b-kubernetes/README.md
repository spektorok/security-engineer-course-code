English | [Русский](#русский)

# Lesson 33. Kubernetes: One Pod Broken Into, the Whole Database Stolen

## What it is

Three pods: a page, an invoice service and a database. All three share one account, and somebody gave it too many rights to make things work. You stand inside the page's pod in a thief's place, get the database password from Kubernetes itself, and then take away the keys and close the doors.

`prepare.sh` starts a small Kubernetes inside Docker, `clean.sh` removes it. The `before` and `after` files are the pods and the rights, `network.yaml` says who may knock on the database, `site-out.yaml` is for level 3. `app.py` is all three programs, `ask.py` asks the thief's questions. `show.sh` runs the whole video, `homework.sh` levels 2 and 3.

You need Docker, `kubectl` and `kind` 0.24 or newer. On Mac: `brew install kind kubectl`. Other systems: https://kind.sigs.k8s.io/docs/user/quick-start/. It takes less than 1 GB of memory and 1.3 GB on the disk. On Windows use WSL, see the [main README](../README.md#windows).

The password is made up. The scripts make their own small cluster named `course` and write its settings into their own file, `course.kubeconfig`, so your other clusters aren't touched. Never ask such questions inside a cluster that isn't yours.

## Level 1. Repeat the lesson

Start the cluster, it takes two or three minutes. Then ask Kubernetes for the database password from inside the page's pod:

```sh
cd s29b-kubernetes
sh prepare.sh
export KUBECONFIG="$PWD/course.kubeconfig"
kubectl exec deploy/site -- python3 ask.py secret
```

```text
200 training-only-not-real
```

Give every pod its own key or none, take the extra rights away, and ask again:

```sh
kubectl apply -f rights-after.yaml -f pods-after.yaml
kubectl rollout status deployment
kubectl delete rolebinding make-it-work
kubectl exec deploy/site -- python3 ask.py secret
```

```text
there is no key in this pod
```

Close the database for everyone except the invoice service:

```sh
kubectl apply -f network.yaml
sleep 5
kubectl exec deploy/site -- python3 ask.py db
```

```text
db did not answer, waited 3 seconds
```

## Level 2. Change one thing

In `pods-after.yaml` delete one line under `site`: `automountServiceAccountToken: false`. It's the first of two such lines in the file. What will the pod get back, and what will the key open now?

```sh
kubectl apply -f pods-after.yaml
kubectl rollout status deployment site
kubectl exec deploy/site -- python3 ask.py key
kubectl exec deploy/site -- python3 ask.py secret
```

Then put the line back.

Level 3, if you like: let the page talk to the invoice service only. The same knock before and after the rule:

```sh
kubectl exec deploy/site -- python3 -c "import socket; socket.create_connection(('kubernetes.default.svc', 443), 3); print('open')"
kubectl apply -f site-out.yaml
sleep 5
kubectl exec deploy/site -- python3 -c "import socket; socket.create_connection(('kubernetes.default.svc', 443), 3); print('open')"
```

First it prints `open`, then `timed out`. Now delete the entry with port 53 from `site-out.yaml` and apply it again. Why does the page break?

## How to clean up

```sh
sh clean.sh
```

It removes the training cluster and its settings file, nothing else. If you ran `homework.sh`, delete `pods-level2.yaml` too.

## If something goes wrong

| You see | What to do |
|---|---|
| `Cannot connect to the Docker daemon` | Docker isn't running |
| `current-context is not set`, or another cluster | the `export KUBECONFIG` line wasn't run in this window |
| the page still gets the password | the old pod is alive: wait for `rollout status`, check that `make-it-work` is deleted |
| the database still answers after `network.yaml` | `kind` is older than 0.24: update it and make the cluster again |
| `ImagePullBackOff` | the cluster can't download the image. Check the internet, wait a minute, or give it the image as a file, see below |

On a Mac with an M chip write `linux/arm64`:

```sh
docker pull python:3.14-alpine
docker save --platform linux/amd64 -o py.tar python:3.14-alpine
kind load image-archive py.tar --name course
kubectl delete pod --all
```

---

<a id="русский"></a>

# Урок 33. Kubernetes: взломали один под, унесли базу

## Что это

Три пода: страница, сервис счетов и база. У всех троих один аккаунт, и кто-то дал ему лишние права, чтобы заработало. Вы встаёте на место вора внутри пода страницы, получаете пароль базы у самого Kubernetes, а потом отбираете ключи и закрываете двери.

`prepare.sh` запускает маленький Kubernetes внутри Docker, `clean.sh` его убирает. Файлы `before` и `after` это поды и права, `network.yaml` говорит, кому можно стучаться в базу, `site-out.yaml` для уровня 3. `app.py` все три программы, `ask.py` задаёт вопросы вора. `show.sh` показывает весь ролик, `homework.sh` уровни 2 и 3.

Нужны Docker, `kubectl` и `kind` 0.24 или новее. На Mac: `brew install kind kubectl`. Остальные системы: https://kind.sigs.k8s.io/docs/user/quick-start/. Памяти уходит меньше 1 ГБ, на диске 1,3 ГБ. На Windows нужен WSL, см. [общий README](../README.md#windows-ru).

Пароль выдуман. Скрипты делают свой маленький кластер с именем `course` и пишут настройки в свой файл `course.kubeconfig`, поэтому другие ваши кластеры не задеты. Никогда не задавайте такие вопросы в чужом кластере.

## Уровень 1. Повторить показ

Запустите кластер, это две-три минуты. Потом спросите у Kubernetes пароль базы изнутри пода страницы:

```sh
cd s29b-kubernetes
sh prepare.sh
export KUBECONFIG="$PWD/course.kubeconfig"
kubectl exec deploy/site -- python3 ask.py secret
```

```text
200 training-only-not-real
```

Дайте каждому поду свой ключ или никакого, уберите лишние права и спросите снова:

```sh
kubectl apply -f rights-after.yaml -f pods-after.yaml
kubectl rollout status deployment
kubectl delete rolebinding make-it-work
kubectl exec deploy/site -- python3 ask.py secret
```

```text
there is no key in this pod
```

Закройте базу для всех, кроме сервиса счетов:

```sh
kubectl apply -f network.yaml
sleep 5
kubectl exec deploy/site -- python3 ask.py db
```

```text
db did not answer, waited 3 seconds
```

## Уровень 2. Изменить одно

В `pods-after.yaml` удалите у `site` одну строку: `automountServiceAccountToken: false`. Она первая из двух таких в файле. Что под получит обратно и что этот ключ теперь откроет?

```sh
kubectl apply -f pods-after.yaml
kubectl rollout status deployment site
kubectl exec deploy/site -- python3 ask.py key
kubectl exec deploy/site -- python3 ask.py secret
```

Потом верните строку.

Уровень 3, по желанию: пусть страница говорит только с сервисом счетов. Один и тот же стук до правила и после:

```sh
kubectl exec deploy/site -- python3 -c "import socket; socket.create_connection(('kubernetes.default.svc', 443), 3); print('open')"
kubectl apply -f site-out.yaml
sleep 5
kubectl exec deploy/site -- python3 -c "import socket; socket.create_connection(('kubernetes.default.svc', 443), 3); print('open')"
```

Сначала `open`, потом `timed out`. Теперь удалите из `site-out.yaml` запись с портом 53 и примените снова. Почему страница сломалась?

## Как убрать за собой

```sh
sh clean.sh
```

Удаляется только учебный кластер и его файл настроек. Если запускали `homework.sh`, удалите и `pods-level2.yaml`.

## Если не получилось

| Что видите | Что сделать |
|---|---|
| `Cannot connect to the Docker daemon` | Docker не запущен |
| `current-context is not set` или чужой кластер | в этом окне не выполнена строка `export KUBECONFIG` |
| страница всё ещё получает пароль | жив старый под: дождитесь `rollout status`, проверьте, удалена ли `make-it-work` |
| после `network.yaml` база всё ещё отвечает | `kind` старше 0.24: обновите и создайте кластер заново |
| `ImagePullBackOff` | кластер не может скачать образ. Проверьте интернет, подождите минуту или передайте образ файлом, команды ниже |

На Mac с чипом M пишите `linux/arm64`:

```sh
docker pull python:3.14-alpine
docker save --platform linux/amd64 -o py.tar python:3.14-alpine
kind load image-archive py.tar --name course
kubectl delete pod --all
```

---

## Answer / Ответ

<details>
<summary>English</summary>

```text
the key says: system:serviceaccount:shop:default
403 secrets "db-password" is forbidden: User "system:serviceaccount:shop:default" cannot get resource "secrets" in API group "" in the namespace "shop"
```

The key is back, but there is no role behind it. Two locks are better than one: no role and no key.

Level 3: without port 53 the pod can't ask DNS, so it doesn't know the address behind the name `invoices`.

</details>

<details>
<summary>По-русски</summary>

```text
the key says: system:serviceaccount:shop:default
403 secrets "db-password" is forbidden: User "system:serviceaccount:shop:default" cannot get resource "secrets" in API group "" in the namespace "shop"
```

Ключ вернулся, но роли за ним нет. Два замка лучше одного: и роли нет, и ключа нет.

Уровень 3: без порта 53 под не может спросить DNS и не знает, какой адрес стоит за именем `invoices`.

</details>
