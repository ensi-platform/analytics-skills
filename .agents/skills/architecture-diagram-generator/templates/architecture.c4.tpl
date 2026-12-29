// Схема решения фичи <slug>.
// Статус: черновик
// Дата статуса: <ДД.ММ.ГГГГ>
// До показа: черновик → на согласовании; после подтверждения: согласована; при изменении ADR/BRD: устарела.
// Основания: BRD v<версия>, ADR v<версия>.
//
// Заполни модель по согласованному ADR: только участники решения и первое плечо
// смежных систем. Тег #new — новый компонент, #changed — изменённый существующий,
// без тега — существующий контекст (серый). Форма и подпись — тип элемента, цвет — только статус изменения. Не меняй виды элементов и формы.
//
// Проверка: npx likec4@latest validate .
// Если подпись наезжает на блок — перенеси её внутри подписи на 2–3 строки
// (перевод строки внутри одинарных кавычек); смысл не сокращай.

specification {
  element actor {
    notation 'Пользователь или роль'
    style {
      shape person
      color muted
    }
  }

  element webapp {
    notation 'Веб-интерфейс: витрина, админ-панель'
    style {
      shape browser
      color muted
    }
  }

  element mobileapp {
    notation 'Мобильное приложение'
    style {
      shape mobile
      color muted
    }
  }

  element service {
    notation 'Сервис, BFF или контейнер'
    style {
      shape component
      color muted
    }
  }

  element database {
    notation 'База данных'
    style {
      shape cylinder
      color muted
    }
  }

  element broker {
    notation 'Брокер сообщений, очередь'
    style {
      shape queue
      color muted
    }
  }

  element filestore {
    notation 'Файловое хранилище'
    style {
      shape cylinder
      color muted
    }
  }

  element external {
    notation 'Внешняя система'
    style {
      shape rectangle
      color muted
    }
  }

  // Статус изменения элемента в решении.
  tag new {
    color #16a34a
  }
  tag changed {
    color #d97706
  }

  // Синяя сплошная стрелка — синхронный HTTP-вызов.
  relationship http {
    color sky
    line solid
  }
  // Оранжевая стрелка — событие через Kafka.
  relationship kafka {
    color amber
    line solid
  }
  // Серая пунктирная стрелка — работа с БД, файлами, иное использование.
  relationship uses {
    color secondary
    line dotted
  }
}

model {
  // Пример — заменить участниками решения. Не копируй в схему всю платформу.
  //
  // customer = actor 'Покупатель'
  // customerApi = service 'Customer API Gateway' { technology 'Go' }
  // changedService = service 'Существующий сервис' {
  //   #changed
  //   technology 'PHP Laravel'
  // }
  // newService = service 'Новый сервис' {
  //   #new
  //   technology 'Go'
  // }
  // db = database 'БД сервиса' { technology 'PostgreSQL' }
  // kafka = broker 'Apache Kafka' { technology 'Kafka' }
  // storage = filestore 'Объектное хранилище' { technology 'S3' }
  //
  // customer -[http]-> customerApi 'работает с заявкой'
  // customerApi -[http]-> newService 'создаёт заявку'
  // newService -[uses]-> db 'читает и сохраняет заявки'
  // newService -[uses]-> storage 'сохраняет вложения'
  // newService -[kafka]-> kafka 'событие новой заявки'
  //
  // Админский вход: Admin GUI → Admin GUI Backend → сервис. Напрямую из GUI
  // в предметный сервис не рисуй.
}

views {
  view index {
    title 'Схема решения: <название фичи>'
    description 'Цвет блока — только статус: зелёный — новое (#new), оранжевый — изменённое (#changed), серый — существующий контекст без изменений. Форма и подпись — тип элемента. Синяя стрелка — HTTP, оранжевая — Kafka, серая пунктирная — работа с хранилищем.'
    routing ortho
    include *
    // Подсветка статуса изменения: цвет блока по тегу.
    style element.tag = #new { color green }
    style element.tag = #changed { color amber }
    autoLayout LeftRight 140 100
  }
}
