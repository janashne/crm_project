const token = () => localStorage.getItem('jwt');

const api = async (url, opts = {}) => {
  const res = await fetch(url, {
    ...opts,
    headers: {
      'Content-Type': 'application/json',
      ...(token() ? { Authorization: `Bearer ${token()}` } : {}),
      ...(opts.headers || {}),
    },
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
};

const statusToCol = {
  todo: 'col-todo',
  in_progress: 'col-in_progress',
  done: 'col-done',
};

function renderTask(task) {
  const col = document.getElementById(statusToCol[task.status]);
  if (!col) return;
  const card = document.createElement('div');
  card.className = 'card';
  card.draggable = true;
  card.dataset.id = task.id;
  card.dataset.status = task.status;
  card.textContent = task.title;

  card.addEventListener('dragstart', e => {
    card.classList.add('dragging');
    e.dataTransfer.setData('text/plain', task.id);
  });
  card.addEventListener('dragend', () => card.classList.remove('dragging'));
  col.appendChild(card);
}

async function loadTasks() {
  const tasks = await api('/api/tasks');
  document.querySelectorAll('.cards').forEach(c => (c.innerHTML = ''));
  tasks.forEach(renderTask);
}

// DnD: обработчики на колонках
document.querySelectorAll('.column').forEach(col => {
  col.addEventListener('dragover', e => e.preventDefault());
  col.addEventListener('drop', async e => {
    e.preventDefault();
    const id = e.dataTransfer.getData('text/plain');
    const card = document.querySelector(`.card[data-id="${id}"]`);
    if (!card) return;

    const newStatus = col.dataset.status;
    const oldStatus = card.dataset.status;
    if (newStatus === oldStatus) return;

    const parent = card.parentElement;
    col.querySelector('.cards').appendChild(card);

    try {
      await api(`/api/tasks/${id}/status`, {
        method: 'PUT',
        body: JSON.stringify({ status: newStatus }),
      });
      card.dataset.status = newStatus;
    } catch (err) {
      // откат
      parent.appendChild(card);
      alert('Не удалось обновить статус: ' + err.message);
    }
  });
});

// AI совет
document.getElementById('ai-advice-btn')?.addEventListener('click', async () => {
  const modal = document.getElementById('ai-modal');
  const answer = document.getElementById('ai-answer');
  answer.textContent = 'Думаю...';
  modal.classList.remove('hidden');
  try {
    const data = await api('/api/ai/advice', { method: 'POST' });
    answer.textContent = data.advice;
  } catch (err) {
    answer.textContent = 'Ошибка: ' + err.message;
  }
});
document.getElementById('ai-close')?.addEventListener('click', () => {
  document.getElementById('ai-modal').classList.add('hidden');
});

document.addEventListener('DOMContentLoaded', loadTasks);