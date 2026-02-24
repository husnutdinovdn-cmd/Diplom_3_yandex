@echo off
if not exist allure-results (
    echo Сначала запустите тесты: pytest
    exit /b 1
)
allure generate allure-results -o allure-report --clean
echo Отчёт сохранён в папке allure-report. Откройте allure-report\index.html
