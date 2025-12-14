function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
const csrftoken = getCookie('csrftoken');

const API_BASE = '/api/';
let currentScore = 0;
let currentQuestionId = null;
let currentLevelId = null;



async function loadLevels() {
    try {
        const response = await fetch(`${API_BASE}levels/`);
        if (!response.ok) throw new Error('Failed to load levels');
        const levels = await response.json();

        const list = document.getElementById('levels-list');
        list.innerHTML = '';

        levels.forEach(level => {
            const div = document.createElement('div');
            div.className = 'level-item';
            div.textContent = level.name;
            div.addEventListener('click', () => selectLevel(level.id, level.name, div)); // pass the element
            list.appendChild(div);
        });

        // Auto-select the first level (Beginner) on page load
        if (levels.length > 0 && !currentLevelId) {
            const firstItem = list.querySelector('.level-item');
            if (firstItem) selectLevel(levels[0].id, levels[0].name, firstItem);
        }
    } catch (err) {
        console.error('Error loading levels:', err);
        document.getElementById('levels-list').innerHTML = '<p style="color:red;">Failed to load levels</p>';
    }
}

// Fixed: now we pass the clicked element directly
function selectLevel(levelId, levelName, clickedElement) {
    currentLevelId = levelId;

    // Remove active class from all, add to clicked one
    document.querySelectorAll('.level-item').forEach(el => el.classList.remove('active'));
    clickedElement.classList.add('active');

    document.getElementById('page-title').textContent = `Jeopardy: ${levelName}`;
    document.getElementById('level-subtitle').textContent = 'Good luck!';
    loadBoard();
}

async function loadBoard() {
    const url = currentLevelId ? `${API_BASE}board/${currentLevelId}/` : `${API_BASE}board/`;
    try {
        const response = await fetch(url);
        if (!response.ok) {
            document.getElementById('board').innerHTML = '<p style="color:yellow; grid-column: 1 / -1;">No questions for this level yet.</p>';
            return;
        }
        const categories = await response.json();
        renderBoard(categories);
    } catch (err) {
        console.error('Error loading board:', err);
        document.getElementById('board').innerHTML = '<p style="color:red;">Error loading board</p>';
    }
}

function renderBoard(categories) {
    const board = document.getElementById('board');
    board.innerHTML = '';

    // Category headers
    categories.forEach(cat => {
        const header = document.createElement('div');
        header.className = 'category-header';
        header.textContent = cat.name.toUpperCase();
        board.appendChild(header);
    });

    // Points rows
    [100, 200, 300, 400, 500].forEach(points => {
        categories.forEach(cat => {
            const q = cat.available_questions.find(item => item.points === points);
            const cell = document.createElement('div');
            cell.className = 'point-cell';
            if (q) {
                cell.textContent = points;
                cell.dataset.questionId = q.id;
                cell.addEventListener('click', () => revealQuestion(q.id));
            } else {
                cell.textContent = '';
                cell.classList.add('used');
            }
            board.appendChild(cell);
        });
    });
}

async function revealQuestion(questionId) {
    try {
        const response = await fetch(`${API_BASE}reveal/${questionId}/`);
        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            alert(errorData.error || 'This question has already been used');
            loadBoard();
            return;
        }
        const data = await response.json();
        showModal(data.question_text, questionId);
    } catch (err) {
        console.error('Error revealing question:', err);
        alert('Failed to load question');
    }
}

function showModal(questionText, questionId) {
    currentQuestionId = questionId;
    document.getElementById('question-text').textContent = questionText;
    document.getElementById('user-answer').value = '';
    document.getElementById('result-message').textContent = '';
    document.getElementById('question-modal').classList.remove('hidden');
    document.getElementById('user-answer').focus();
}

async function submitAnswer() {
    const userAnswer = document.getElementById('user-answer').value.trim();
    if (!userAnswer || !currentQuestionId) return;

    try {
        const response = await fetch(`${API_BASE}submit-answer/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrftoken  // Add this line
            },
            body: JSON.stringify({
                question_id: currentQuestionId,
                user_answer: userAnswer
            })
        });

        const data = await response.json();

        const msgEl = document.getElementById('result-message');
        if (data.is_correct) {
            currentScore += data.points;
            msgEl.textContent = `Correct! +${data.points} points`;
            msgEl.style.color = 'lime';
        } else {
            msgEl.textContent = `Wrong. The correct answer is: "${data.correct_answer}"`;
            msgEl.style.color = 'red';
        }

        document.getElementById('score').textContent = currentScore;

        setTimeout(() => {
            document.getElementById('question-modal').classList.add('hidden');
            loadBoard();
        }, 2000);
    } catch (err) {
        console.error('Error submitting answer:', err);
    }
}

async function resetGame() {
    if (!confirm('Reset all questions for this level? Score will be lost.')) return;
    try {
        await fetch(`${API_BASE}reset/`, { 
            method: 'POST',
            headers: {
                'X-CSRFToken': csrftoken
            }
        });
        currentScore = 0;
        document.getElementById('score').textContent = '0';
        loadBoard();
    } catch (err) {
        alert('Reset failed – make sure the reset endpoint exists');
    }
}

// Event listeners
document.getElementById('submit-btn').addEventListener('click', submitAnswer);
document.getElementById('reset-btn').addEventListener('click', resetGame);

document.getElementById('user-answer').addEventListener('keypress', e => {
    if (e.key === 'Enter') submitAnswer();
});

document.getElementById('question-modal').addEventListener('click', e => {
    if (e.target === document.getElementById('question-modal')) {
        document.getElementById('question-modal').classList.add('hidden');
    }
});

// Start
loadLevels();