import requests

def get_ai_advice(tasks):
    task_text = "\n".join(
        f"- {task['title']}: {task['description']}"
        for task in tasks
    )

    prompt = f"""
    Ты помощник менеджера проектов.
    Проанализируй задачи и предложи,
    с какой лучше начать рабочий день.

    Задачи:
    {task_text}

    Дай краткую рекомендацию на русском языке.
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        response.raise_for_status()
        return response.json()["response"]

    except requests.RequestException:
        return "Не удалось подключиться к локальной модели ИИ."