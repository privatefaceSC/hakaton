# Установка Docker в WSL2 - Пошаговая инструкция

## Шаг 1: Установка/Обновление WSL2

### В PowerShell (от имени администратора):

```powershell
# Установка WSL (если еще не установлен)
wsl --install

# Установка WSL2 как версию по умолчанию
wsl --set-default-version 2

# Проверка версии
wsl --list --verbose
```

Если WSL уже установлен, обновите до WSL2:
```powershell
wsl --update
```

Перезагрузите компьютер после установки.

## Шаг 2: Установка Ubuntu в WSL

```powershell
# Установка Ubuntu (если еще не установлена)
wsl --install -d Ubuntu

# Запуск Ubuntu
wsl
```

При первом запуске создайте имя пользователя и пароль.

## Шаг 3: Установка Docker в WSL

Выполните следующие команды **в терминале WSL Ubuntu**:

```bash
# 1. Обновление системы
sudo apt-get update
sudo apt-get upgrade -y

# 2. Установка необходимых пакетов
sudo apt-get install -y \
    ca-certificates \
    curl \
    gnupg \
    lsb-release

# 3. Добавление GPG ключа Docker
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

# 4. Добавление репозитория Docker
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# 5. Установка Docker Engine
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 6. Добавление текущего пользователя в группу docker
sudo usermod -aG docker $USER

# 7. Запуск Docker
sudo service docker start
```

## Шаг 4: Перезапуск WSL

Закройте все окна WSL и в PowerShell выполните:
```powershell
wsl --shutdown
```

Затем снова откройте WSL.

## Шаг 5: Проверка установки

В WSL выполните:
```bash
# Проверка версии Docker
docker --version

# Проверка Docker Compose
docker compose version

# Проверка работы Docker
docker run hello-world
```

Если команда `docker run hello-world` работает без `sudo` - установка прошла успешно!

## Шаг 6: Автозапуск Docker при старте WSL

Создайте файл запуска:
```bash
echo '# Start Docker daemon automatically
if [ -z "$(ps aux | grep dockerd | grep -v grep)" ]; then
    sudo service docker start
fi' >> ~/.bashrc

# Или добавьте в sudoers для запуска без пароля
echo "$USER ALL=(ALL) NOPASSWD: /usr/sbin/service docker start" | sudo tee /etc/sudoers.d/docker-start
```

## Шаг 7: Запуск проекта

Перейдите в папку проекта:
```bash
# Переход на диск D в WSL
cd /mnt/d/ivan/hakaton

# Запуск Docker Compose
docker compose up -d

# Просмотр логов
docker compose logs -f
```

## Распространенные проблемы

### Проблема: "Cannot connect to the Docker daemon"

**Решение:**
```bash
sudo service docker start
```

### Проблема: "permission denied" при запуске docker

**Решение:**
```bash
# Добавьте пользователя в группу docker еще раз
sudo usermod -aG docker $USER

# Перезапустите WSL
exit
# В PowerShell:
wsl --shutdown
# Откройте WSL снова
```

### Проблема: WSL2 не видит GPU

**Решение:**
1. Убедитесь, что используется WSL2: `wsl --list --verbose`
2. Установите последние драйверы NVIDIA для Windows
3. Установите NVIDIA Container Toolkit в WSL:

```bash
distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | sudo tee /etc/apt/sources.list.d/nvidia-docker.list

sudo apt-get update
sudo apt-get install -y nvidia-docker2
sudo service docker restart
```

### Проблема: Медленная работа Docker в WSL

**Решение:**
1. Храните файлы проекта в файловой системе WSL (`~`), а не на Windows дисках (`/mnt/c/`, `/mnt/d/`)
2. Скопируйте проект:
```bash
cp -r /mnt/d/ivan/hakaton ~/hakaton
cd ~/hakaton
```

## Альтернатива: Docker Desktop для Windows

Если возникают проблемы с установкой в WSL, можно использовать Docker Desktop:

1. Скачайте Docker Desktop: https://www.docker.com/products/docker-desktop/
2. Установите с включенной опцией WSL2 backend
3. В настройках Docker Desktop включите интеграцию с WSL2
4. Используйте команды docker прямо из WSL

## Полезные команды

```bash
# Проверка статуса Docker
sudo service docker status

# Остановка Docker
sudo service docker stop

# Перезапуск Docker
sudo service docker restart

# Просмотр запущенных контейнеров
docker ps

# Просмотр всех контейнеров
docker ps -a

# Удаление всех остановленных контейнеров
docker container prune

# Удаление неиспользуемых образов
docker image prune

# Освобождение места
docker system prune -a
```

## Готово! 🎉

Теперь Docker установлен и готов к работе в WSL2. Можете запускать проект:

```bash
cd /mnt/d/ivan/hakaton
./start.sh
```

Или:
```bash
docker compose up -d
```



