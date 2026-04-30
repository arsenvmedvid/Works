const taskForm = document.getElementById('taskForm');
const tasksContainer = document.getElementById('tasksContainer');

let tasks = JSON.parse(localStorage.getItem('myTasks')) || [];

function renderTasks() {
    tasksContainer.innerHTML = '';
    
    tasks.forEach((task, index) => {
        const card = document.createElement('div');
        card.className = 'task-card';
        
        card.innerHTML = `
            <div class="task-header">
                <h3>${task.title}</h3>
                <span class="category-tag">${task.category}</span>
            </div>
            <span class="task-time">Створено: ${task.time}</span>
            <button class="delete-btn" onclick="deleteTask(${index})">Видалити</button>`;
        tasksContainer.appendChild(card);
    });
}

taskForm.addEventListener('submit', (e) => {
    e.preventDefault();

    const title = document.getElementById('taskTitle').value;
    const category = document.getElementById('taskCategory').value;
    const now = new Date();
    const timeString = now.getHours().toString().padStart(2, '0') + ":" + 
                        now.getMinutes().toString().padStart(2, '0');

    tasks.push({
        title: title,
        category: category,
        time: timeString
    });

    saveAndRender();
    taskForm.reset();
});

function deleteTask(index) {
    tasks.splice(index, 1);
    saveAndRender();
}

function saveAndRender() {
    localStorage.setItem('myTasks', JSON.stringify(tasks));
    renderTasks();
}

renderTasks();