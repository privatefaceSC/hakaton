let selectedFiles = [];
let sessionId = null;
let downloadFileId = null;

// Ждем загрузки DOM
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM загружен, инициализация...');
    
    // DOM элементы
    const uploadArea = document.getElementById('uploadArea');
    const fileInput = document.getElementById('fileInput');
    const fileList = document.getElementById('fileList');
    const uploadBtn = document.getElementById('uploadBtn');
    const processBtn = document.getElementById('processBtn');
    const downloadBtn = document.getElementById('downloadBtn');
    const resetBtn = document.getElementById('resetBtn');
    const progressBar = document.getElementById('progressBar');
    const progressText = document.getElementById('progressText');
    const formatSelect = document.getElementById('formatSelect');

    console.log('Элементы найдены:', {
        uploadArea: !!uploadArea,
        fileInput: !!fileInput,
        uploadBtn: !!uploadBtn
    });

    // Drag & Drop
    uploadArea.addEventListener('click', () => fileInput.click());

    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.classList.add('dragover');
    });

    uploadArea.addEventListener('dragleave', () => {
        uploadArea.classList.remove('dragover');
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.classList.remove('dragover');
        handleFiles(e.dataTransfer.files);
    });

    fileInput.addEventListener('change', (e) => {
        handleFiles(e.target.files);
    });

    function handleFiles(files) {
        console.log('Файлы выбраны:', files.length);
        selectedFiles = Array.from(files);
        displayFiles();
        uploadBtn.disabled = selectedFiles.length === 0;
        console.log('Кнопка активна:', !uploadBtn.disabled);
    }

    function displayFiles() {
        fileList.innerHTML = '';
        selectedFiles.forEach((file, index) => {
            const div = document.createElement('div');
            div.className = 'file-item';
            div.innerHTML = `
                <span class="file-name">${file.name}</span>
                <span class="file-remove" data-index="${index}">✖</span>
            `;
            // Добавляем обработчик через addEventListener вместо onclick
            div.querySelector('.file-remove').addEventListener('click', () => removeFile(index));
            fileList.appendChild(div);
        });
    }

    function removeFile(index) {
        console.log('Удаление файла:', index);
        selectedFiles.splice(index, 1);
        displayFiles();
        uploadBtn.disabled = selectedFiles.length === 0;
    }

    // Загрузка файлов
    uploadBtn.addEventListener('click', async () => {
    if (selectedFiles.length === 0) return;

    const formData = new FormData();
    selectedFiles.forEach(file => {
        formData.append('files', file);
    });

    uploadBtn.disabled = true;
    uploadBtn.textContent = 'Загрузка...';

    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            sessionId = data.session_id;
            showSection('processing-section');
            processBtn.disabled = false;
            setProgress(30, 'Файлы загружены. Готовы к обработке.');
        } else {
            alert('Ошибка: ' + data.error);
        }
    } catch (error) {
        alert('Ошибка загрузки: ' + error.message);
    } finally {
        uploadBtn.disabled = false;
        uploadBtn.textContent = 'Загрузить файлы';
    }
    });

    // Обработка и генерация
    processBtn.addEventListener('click', async () => {
    if (!sessionId) return;

    processBtn.disabled = true;
    processBtn.textContent = 'Обработка...';
    setProgress(40, 'Парсинг документов...');

    try {
        await new Promise(resolve => setTimeout(resolve, 1000));
        setProgress(60, 'Анализ через AI модель...');

        await new Promise(resolve => setTimeout(resolve, 2000));
        setProgress(80, 'Генерация презентации...');

        const response = await fetch('/api/process', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: sessionId,
                format: formatSelect.value
            })
        });

        const data = await response.json();

        if (response.ok) {
            downloadFileId = data.file_id;
            setProgress(100, 'Готово!');
            await new Promise(resolve => setTimeout(resolve, 500));
            showSection('result-section');
        } else {
            alert('Ошибка обработки: ' + data.error);
            setProgress(0, 'Ошибка обработки');
        }
    } catch (error) {
        alert('Ошибка: ' + error.message);
        setProgress(0, 'Ошибка');
    } finally {
        processBtn.disabled = false;
        processBtn.textContent = 'Создать презентацию';
    }
    });

    // Скачивание
    downloadBtn.addEventListener('click', () => {
    if (downloadFileId) {
        window.location.href = `/api/download/${downloadFileId}`;
    }
    });

    // Сброс
    resetBtn.addEventListener('click', () => {
    selectedFiles = [];
    sessionId = null;
    downloadFileId = null;
    fileList.innerHTML = '';
    setProgress(0, 'Ожидание...');
    showSection('upload-section');
    uploadBtn.disabled = true;
    processBtn.disabled = true;
    });

    // Утилиты
    function showSection(sectionId) {
        document.querySelectorAll('.section').forEach(section => {
            section.classList.remove('active');
        });
        document.getElementById(sectionId).classList.add('active');
    }

    function setProgress(percent, text) {
        progressBar.style.width = percent + '%';
        progressText.textContent = text;
    }

    console.log('Инициализация завершена!');
});



