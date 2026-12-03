const API = "/tasks";

async function loadTasks() {
    const response = await fetch(API);
    const tasks = await response.json();

    const taskList = document.getElementById("taskList");
    taskList.innerHTML = "";

    tasks.forEach(task => {
        const div = document.createElement("div");
        div.className = "task";

        const title = document.createElement("h3");
        title.textContent = task.title;

        if (task.completed) {
            title.classList.add("completed");
        }

        const description = document.createElement("p");
        description.textContent = task.description;

        const statusButton = document.createElement("button");
        statusButton.textContent = task.completed
            ? "Mark Pending"
            : "Complete";

        statusButton.onclick = () => toggleTask(task);

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.onclick = () => deleteTask(task.id);

        div.append(title, description, statusButton, deleteButton);
        taskList.appendChild(div);
    });
}

document.getElementById("taskForm").addEventListener("submit", async e => {
    e.preventDefault();

    const title = document.getElementById("title").value;
    const description = document.getElementById("description").value;

    await fetch(API, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({title, description})
    });

    e.target.reset();
    loadTasks();
});

async function toggleTask(task) {
    await fetch(`${API}/${task.id}`, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            title: task.title,
            description: task.description,
            completed: !task.completed
        })
    });

    loadTasks();
}

async function deleteTask(id) {
    await fetch(`${API}/${id}`, {
        method: "DELETE"
    });

    loadTasks();
}

loadTasks();