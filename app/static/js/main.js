console.log("CRM System успешно загружена!");
const API = "/api";

function getToken() {
    return localStorage.getItem("access_token");
}

async function loadTasks() {
    const response = await fetch(`${API}/tasks`, {
        headers: {
            "Authorization": `Bearer ${getToken()}`
        }
    });

    if (!response.ok) {
        console.error("Не удалось загрузить задачи");
        return;
    }

    const tasks = await response.json();

    document.querySelectorAll(".task-list").forEach(
        column => column.innerHTML = ""
    );

    tasks.forEach(task => {
        const card = document.createElement("div");

        card.className = "task-card";
        card.draggable = true;
        card.dataset.id = task.id;
        card.textContent = task.title;

        card.addEventListener("dragstart", () => {
            card.classList.add("dragging");
        });

        card.addEventListener("dragend", () => {
            card.classList.remove("dragging");
        });

        const columnId = {
            "Todo": "todo",
            "In Progress": "in-progress",
            "Done": "done"
        }[task.status];

        document.getElementById(columnId).appendChild(card);
    });
}

document.querySelectorAll(".column").forEach(column => {
    column.addEventListener("dragover", event => {
        event.preventDefault();
    });

    column.addEventListener("drop", async event => {
        event.preventDefault();

        const card = document.querySelector(".dragging");
        if (!card) return;

        const oldParent = card.parentElement;
        const oldNext = card.nextSibling;
        const newStatus = column.dataset.status;

        column.querySelector(".task-list").appendChild(card);

        const response = await fetch(
            `${API}/tasks/${card.dataset.id}`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${getToken()}`
                },
                body: JSON.stringify({status: newStatus})
            }
        );

        if (!response.ok) {
            oldParent.insertBefore(card, oldNext);
            alert("Не удалось изменить статус задачи");
        }
    });
});

if (document.querySelector(".board")) {
    loadTasks();
}
// --- БЛОК ДЛЯ ОБРАБОТКИ ВХОДА ---
// Используем ID "loginForm", как в вашем HTML
const loginForm = document.getElementById('loginForm'); 

if (loginForm) {
    loginForm.addEventListener('submit', async (event) => {
        event.preventDefault(); // Отменяем перезагрузку страницы

        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;

        // Отправляем запрос на сервер
        const response = await fetch(`${API}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            // Сохраняем токен и переходим на дашборд
            localStorage.setItem("access_token", data.access_token);
            window.location.href = "/dashboard";
        } else {
            // Если ошибка — выводим сообщение на страницу
            const messageEl = document.getElementById('message');
            if (messageEl) {
                messageEl.textContent = data.error || "Ошибка входа. Проверьте email и пароль.";
                messageEl.style.color = "red";
            } else {
                alert(data.error || "Ошибка входа");
            }
        }
    });
}
// --- БЛОК ДЛЯ ОБРАБОТКИ РЕГИСТРАЦИИ ---
const registerForm = document.getElementById('registerForm'); 

if (registerForm) {
    registerForm.addEventListener('submit', async (event) => {
        event.preventDefault(); // Отменяем перезагрузку страницы

        const username = document.getElementById('username').value;
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;

        // Отправляем запрос на сервер
        const response = await fetch(`${API}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password })
        });

        const data = await response.json();

        if (response.ok) {
            alert("Регистрация успешна! Теперь войдите.");
            window.location.href = "/login"; // Перекидываем на страницу входа
        } else {
            const messageEl = document.getElementById('message');
            if (messageEl) {
                messageEl.textContent = data.error || "Ошибка регистрации";
                messageEl.style.color = "red";
            } else {
                alert(data.error || "Ошибка регистрации");
            }
        }
    });
}

const aiButton = document.getElementById("aiButton");

if (aiButton) {
    aiButton.addEventListener("click", async () => {
        const response = await fetch("/api/ai/advice", {
            headers: {
                "Authorization": `Bearer ${getToken()}`
            }
        });

        const data = await response.json();

        document.getElementById("aiText").textContent =
            data.advice || data.error || "Нет ответа";

        document.getElementById("aiResult").style.display = "block";
    });
}