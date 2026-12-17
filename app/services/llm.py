def get_advice(tasks: list[dict]) -> str:
    if not tasks:
        return "Сейчас нет задач в работе. Возьмите задачу из Todo и переведите в In Progress."

    titles = [t["title"] for t in tasks]
    first = titles[0]

    return (
        f"Анализ задач в работе ({len(tasks)}): {', '.join(titles)}.\n\n"
        f"Рекомендация: начните с «{first}» — она уже в работе и её нужно довести до Done. "
        f"Остальные задачи можно оставить в In Progress, но не брать новые, пока текущая не завершена."
    )