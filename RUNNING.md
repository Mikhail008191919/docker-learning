# Запуск заданий

Каждый блок выполняется отдельно. Команду `cd NN` выполняй из корня репозитория. Все команды `sudo docker` вводятся в терминале Ubuntu.

## 01. Создание образа

```bash
cd 01
sudo docker build -t myimage:latest .
sudo docker run --rm myimage:latest
sudo docker image ls
sudo docker build --pull -t myimage:latest .
```

## 02. Имя Dockerfile и контекст сборки

```bash
cd 02
sudo docker build -t myimage:latest -f Dockerfile_free_name appdir/
sudo docker run --rm myimage:latest
```

## 03. Наследование образов

```bash
cd 03
sudo docker build -t myimage:1 app1dir/
sudo docker build -t myimage:2 app2dir/
sudo docker run --rm myimage:1
sudo docker run --rm myimage:2
sudo docker run --rm myimage:2 python app1.py
```

## 04. Рабочая директория WORKDIR

Контекст сборки — папка 04, поэтому используется точка, а путь Dockerfile задаётся через `-f`.

```bash
cd 04
sudo docker build -t myimage:latest -f appdir/Dockerfile .
sudo docker run --rm myimage:latest
```

## 05. Установка зависимостей RUN

Ожидается `Response code: 200`; нужен доступ к example.com.

```bash
cd 05
sudo docker build -t myimage:latest .
sudo docker run --rm myimage:latest
```

## 06. Две формы CMD

В исполняемой форме `ps` получает PID 1; в форме оболочки PID 1 занимает `sh`.

```bash
cd 06
sudo docker build -t myimage:1 -f Dockerfile1 .
sudo docker build -t myimage:2 -f Dockerfile2 .
sudo docker run --rm myimage:1
sudo docker run --rm myimage:2
```

## 07. Переменные окружения ENV

```bash
cd 07
sudo docker build -t myimage:latest .
sudo docker run --rm myimage:latest
sudo docker run --rm -e USERNAME=Mikhail myimage:latest
```

## 08. ENTRYPOINT и аргументы CMD

Форма оболочки не передаёт CMD программе top, поэтому первый контейнер работает до остановки. Во второй форме получаем два обновления, а с `-n1` — одно.

```bash
cd 08
sudo docker build -t myimage:1 -f Dockerfile1 .
sudo docker build -t myimage:2 -f Dockerfile2 .
sudo docker run -d --name lesson08-shell myimage:1
sudo docker logs --tail 30 lesson08-shell
sudo docker stop lesson08-shell
sudo docker rm lesson08-shell
sudo docker run --rm myimage:2
sudo docker run --rm myimage:2 -n1
```

## 09. Подключение каталога (bind mount)

Это bind mount: контейнер читает файл из каталога Ubuntu.

```bash
cd 09
sudo docker build -t myimage:latest .
sudo docker run --rm -v "$(pwd)/filedir:/home/filedir" myimage:latest
```

## 10. Именованный том

После удаления контейнера содержимое остаётся в томе. Последняя команда читает его через временный контейнер.

```bash
cd 10
sudo docker build -t myimage:latest .
sudo docker volume create newvolume
sudo docker run --rm -v "$(pwd)/filedir:/home/filedir" -v newvolume:/home/otherfiledir myimage:latest
sudo docker volume inspect newvolume
sudo docker run --rm -v newvolume:/data python:3 cat /data/text.txt
```

## 11. Сеть bridge

Если сеть `my-net` уже существует, пропусти её создание. Имена контейнеров должны быть свободны. На пользовательском bridge работает обращение по имени.

```bash
cd 11
sudo docker build -t myimage:latest .
sudo docker run -d --rm --name mycontainer1 myimage:latest
sudo docker run -d --rm --name mycontainer2 myimage:latest
sudo docker network inspect bridge
sudo docker exec mycontainer2 ip addr show
container1_ip=$(sudo docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' mycontainer1)
sudo docker exec mycontainer2 ping -c 4 "$container1_ip"
sudo docker network create my-net
sudo docker run -d --rm --network my-net --name mycontainer3 myimage:latest
sudo docker run -d --rm --network my-net --name mycontainer4 myimage:latest
sudo docker network inspect my-net
sudo docker exec mycontainer4 ping -c 4 mycontainer3
ip addr show
sudo docker stop mycontainer1 mycontainer2 mycontainer3 mycontainer4
```

## 12. Сеть host

Контейнер использует сетевое пространство имён хоста.

```bash
cd 12
sudo docker build -t myimage:latest .
sudo docker run -it --rm --network host myimage:latest /bin/bash
# Внутри контейнера:
ip addr show
exit
```

## 13. Сеть macvlan

Перед выполнением проверь `ip addr show` и `ip route`. Пример рассчитан на Ubuntu с интерфейсом enp0s3, IP 10.0.2.15 и шлюзом 10.0.2.2. В другой сети замени параметры; выбери свободные адреса. Если pub_net уже есть, сначала проверь её через `docker network inspect pub_net`. Проверяется связь между контейнерами; доступность хоста и внешней сети зависит от настройки macvlan и VirtualBox.

```bash
cd 13
sudo docker build -t myimage:latest .
sudo docker network create -d macvlan --subnet=10.0.2.0/24 --gateway=10.0.2.2 --ip-range=10.0.2.224/28 --aux-address="ubuntu=10.0.2.15" -o parent=enp0s3 pub_net
sudo docker run -d --rm --name macvlan1 --network pub_net --ip 10.0.2.225 myimage:latest
sudo docker run -d --rm --name macvlan2 --network pub_net --ip 10.0.2.226 myimage:latest
sudo docker exec macvlan2 ip addr show
sudo docker exec macvlan2 ping -c 4 10.0.2.225
sudo docker stop macvlan1 macvlan2
```

## 14. Диагностика и управление контейнером

Для непрерывного просмотра можно выполнить `sudo docker logs -f newcontainer`. Ctrl+C завершает просмотр журнала. После stop контейнер остаётся в списке `ps -a` до rm.

```bash
cd 14
sudo docker build -t myimage:latest .
sudo docker run -d --name newcontainer myimage:latest
sudo docker logs newcontainer
sudo docker exec newcontainer python --version
sudo docker inspect newcontainer
sudo docker stop newcontainer
sudo docker ps -a --filter name=newcontainer
sudo docker rm newcontainer
```
