#!/usr/bin/env python3
"""
Скрипт для создания базы данных и таблиц.
Запускается один раз при инициализации проекта.
"""
import sys
import os

# Добавляем корневую директорию проекта в путь Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import create_database, create_tables

if __name__ == "__main__":
    print("Создание базы данных и таблиц...")
    create_database()
    create_tables()
    print("Готово!")