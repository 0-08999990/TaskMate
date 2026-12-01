
const API_URL = "/api/tasks";

let tasks = [];

const taskForm = document.getElementById("taskForm");
const taskContainer = document.getElementById("taskContainer");
const filterSelect = document.getElementById("filter");

// Menampilkan tanggal
document.getElementById("currentDate").textContent =
    new Date().toLocaleDateString("id-ID", {
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric"
    });

// Mengamankan teks sebelum ditampilkan ke HTML
function escapeHTML(text) {
    return String(text ?? "").replace(/[&<>"']/g, function(char) {
        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        }[char];
    });
}

// Mengambil data tugas dari API
async function loadTasks() {
    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Gagal mengambil data tugas");
        }

        tasks = await response.json();

        renderTasks();
        updateStatistics();

    } catch (error) {
        taskContainer.innerHTML =
            '<p class="empty">Gagal memuat tugas. Periksa koneksi server.</p>';

        console.error(error);
    }
}

// Memperbarui statistik
function updateStatistics() {
    const total = tasks.length;
    const completed = tasks.filter(task => task.completed === 1).length;
    const pending = total - completed;

    document.getElementById("totalTasks").textContent = total;
    document.getElementById("completedTasks").textContent = completed;
    document.getElementById("pendingTasks").textContent = pending;
}

// Menampilkan daftar tugas
function renderTasks() {
    const filter = filterSelect.value;

    let filteredTasks = tasks;

    if (filter === "pending") {
        filteredTasks = tasks.filter(task => task.completed === 0);
    } else if (filter === "completed") {
        filteredTasks = tasks.filter(task => task.completed === 1);
    }

    if (filteredTasks.length === 0) {
        taskContainer.innerHTML =
            '<p class="empty">Belum ada tugas untuk ditampilkan.</p>';
        return;
    }

    taskContainer.innerHTML = filteredTasks.map(task => `
        <div class="task-item">
            <div class="task-info">
                <h3 class="${task.completed ? "completed-title" : ""}">
                    ${escapeHTML(task.title)}
                </h3>

                <p>${escapeHTML(task.description)}</p>

                <span class="priority ${escapeHTML(task.priority)}">
                    ${escapeHTML(task.priority)}
                </span>
            </div>

            <div class="task-actions">
                <button class="btn-done"
                    onclick="toggleTask(${task.id})">
                    ${task.completed ? "Batal" : "Selesai"}
                </button>

                <button class="btn-edit"
                    onclick="editTask(${task.id})">
                    Edit
                </button>

                <button class="btn-delete"
                    onclick="deleteTask(${task.id})">
                    Hapus
                </button>
            </div>
        </div>
    `).join("");
}

// Menambahkan tugas
taskForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const title = document.getElementById("title").value.trim();
    const description = document.getElementById("description").value.trim();
    const priority = document.getElementById("priority").value;

    if (!title) {
        alert("Judul tugas wajib diisi!");
        return;
    }

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title,
                description,
                priority
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Gagal menambahkan tugas");
        }

        alert("Tugas berhasil ditambahkan!");

        taskForm.reset();

        await loadTasks();

    } catch (error) {
        alert(error.message);
    }
});

// Mengubah status tugas
async function toggleTask(id) {
    try {
        const response = await fetch(`${API_URL}/${id}/toggle`, {
            method: "PATCH"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        await loadTasks();

    } catch (error) {
        alert(error.message);
    }
}

// Mengedit tugas
async function editTask(id) {
    const task = tasks.find(item => item.id === id);

    if (!task) return;

    const title = prompt("Masukkan judul baru:", task.title);

    if (title === null) return;

    if (!title.trim()) {
        alert("Judul tugas tidak boleh kosong!");
        return;
    }

    const description = prompt(
        "Masukkan deskripsi baru:",
        task.description
    );

    if (description === null) return;

    const priority = prompt(
        "Prioritas: Low, Normal, atau High",
        task.priority
    );

    if (priority === null) return;

    if (!["Low", "Normal", "High"].includes(priority.trim())) {
        alert("Prioritas harus Low, Normal, atau High!");
        return;
    }

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title: title.trim(),
                description: description.trim(),
                priority: priority.trim()
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        alert("Tugas berhasil diperbarui!");

        await loadTasks();

    } catch (error) {
        alert(error.message);
    }
}

// Menghapus tugas
async function deleteTask(id) {
    const confirmation = confirm(
        "Apakah kamu yakin ingin menghapus tugas ini?"
    );

    if (!confirmation) return;

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        alert("Tugas berhasil dihapus!");

        await loadTasks();

    } catch (error) {
        alert(error.message);
    }
}

// Filter tugas
filterSelect.addEventListener("change", renderTasks);

// Memuat tugas ketika halaman dibuka
loadTasks();
