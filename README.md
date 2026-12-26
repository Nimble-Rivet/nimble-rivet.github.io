# Nimble Rivet

Двуязычный статический сайт студии для **https://nimble-rivet.github.io/**.

## Публикация на GitHub Pages

Сайт готов к публикации из корня ветки `main`, без Node.js, npm и стороннего сервера.

1. Отправьте содержимое репозитория в `Nimble-Rivet/nimble-rivet.github.io`.
2. Откройте **Settings → Pages**.
3. Выберите **Deploy from a branch → main → /(root) → Save**.
4. Дождитесь успешной задачи Pages во вкладке Actions. Адрес опубликованного сайта появится в Settings → Pages.

Все файлы находятся в корне репозитория: вложенные папки для публикации не нужны. Файл `.nojekyll` отключает обработку Jekyll. Все страницы уже сгенерированы. Для загрузки через GitHub **Add file → Upload files** перетащите все файлы сайта в корень репозитория: сам ZIP загружать вместо файлов не нужно.

## Страницы

| Назначение | Русский | English |
| --- | --- | --- |
| Главная | `/` | `/en.html` |
| Политики | `/privacy.html` | `/en-privacy.html` |
| Retendly | `/privacy-retendly.html` | `/en-privacy-retendly.html` |
| Listback | `/privacy-listback.html` | `/en-privacy-listback.html` |
| Matcholio | `/privacy-matcholio.html` | `/en-privacy-matcholio.html` |
| PaintScanner | `/privacy-paintscanner.html` | `/en-privacy-paintscanner.html` |
| Scoop Story | `/privacy-scoopstory.html` | `/en-privacy-scoopstory.html` |
| Dino Dig | `/privacy-dinodig.html` | `/en-privacy-dinodig.html` |
| Ribbon Rush | `/privacy-ribbonrush.html` | `/en-privacy-ribbonrush.html` |
| Cat Nap | `/privacy-catnap.html` | `/en-privacy-catnap.html` |
| Stamp Factory | `/privacy-stampfactory.html` | `/en-privacy-stampfactory.html` |
| Nesties | `/privacy-nesties.html` | `/en-privacy-nesties.html` |
| Сайт и поддержка | `/privacy-site.html` | `/en-privacy-site.html` |

Политика Ribbon Rush 0.2.0 также доступна на [французском](fr-privacy-ribbonrush.html), [немецком](de-privacy-ribbonrush.html) и [испанском](es-privacy-ribbonrush.html). При обновлении политики измените все пять файлов `policy-ribbonrush.*.md` и запустите генерацию и проверку.

Для Stamp Factory 0.1.0 доступны также [французский](fr-privacy-stampfactory.html), [немецкий](de-privacy-stampfactory.html) и [испанский](es-privacy-stampfactory.html) переводы.

Политика Nesties 0.1.0 (1) также доступна на французском (`/fr-privacy-nesties.html`), немецком (`/de-privacy-nesties.html`) и испанском (`/es-privacy-nesties.html`) языках.

Политики доступны напрямую, без JavaScript, авторизации и скачивания файлов. Ссылки для Play Console начинают работать только после успешной публикации сайта. Текст PaintScanner соответствует версии 0.64-native (64), Scoop Story — 0.2.0. Остальные политики проверены по состоянию исходников на 29 октября 2026 года. При изменении обработки данных их необходимо обновлять.

## Редактирование

- Главные тексты и шаблоны страниц: `build.py`.
- Политики: `policy-*.md`.
- Оформление: `style.css`.
- Изображения и шрифт: в корне репозитория; происхождение и лицензия — `ASSETS.md`.

После изменений текстов или политик выполните:

```sh
python3 build.py
python3 check.py
```

Затем отправьте и исходники, и обновлённые HTML-файлы в `main`. CSS и изображения не требуют повторной генерации.

## Локальный просмотр

```sh
python3 -m http.server 8789 --bind 127.0.0.1
```

Откройте `http://127.0.0.1:8789/`. Используйте HTTP-сервер: адреса страниц и ресурсов рассчитаны на корень сайта, а не на `file://`.

## Содержимое

На сайте нет аналитики, cookies, внешних шрифтов, форм и клиентского JavaScript. Переключатель RU/EN ведёт на соответствующую версию текущей страницы. Контакт открывает почтовое приложение. Снимки экранов показывают демонстрационные данные.

Подтверждённых ссылок на опубликованные приложения пока нет. После публикации добавьте реальные ссылки магазинов и обновите сообщение о доступности в `build.py`. Не заменяйте их примерными адресами пакетов.

Для Retendly политика отдельно описывает системное резервирование Android и необязательное подключение Google Drive; сайт не обещает проверенную доступность облачного резервирования во всех сборках. Политики приложений не заменяют заполнение раздела Data safety и добавление ссылки внутри приложений.

Поддержка: **nimblerivet@gmail.com**.
