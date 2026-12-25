# food-inventory
A project for tracking the inflow and outflow of inventory for small businesses

## Зачем это нужно
Есть точка фастфуда, у нее была проблема с учетом данных приходящих и уходящих продуктов, учетом остатков. Раньше учет велся в тетрадях, мой проект решает эту проблему автоматизируя учет

## технологии
python, django, sqlite, html/css, подробнее о версиях в requirements.txt

## Как запустить
1. Склонируйте репозиторий и перейдите в папку
git clone https://github.com/packtypack-alt/food-inventory
cd food-inventory

2. Создайте и активируйте виртуальное окружение
python -m venv .venv
source .venv/Scripts/activate

3. Установите зависимости
pip install -r requirements.txt 

4. Сделайте миграцию базы данных
python manage.py migrate

5. Создайте супер-пользователя для входа в админку
python manage.py createsuperuser

6. запустите сервер и наслаждайтесь проектом 
python manage.py runserver


## План развития
Закупки, списания, прогноз по дням недели, свой порог для каждой точки(сейчас стоит один для всех) и хотелось бы сделать ввод остатков всех продуктов сразу 
