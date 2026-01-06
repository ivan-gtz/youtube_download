const fetchBtn = document.getElementById('fetch-info-btn');
const urlInput = document.getElementById('video-url');
const loading = document.getElementById('loading');
const videoInfo = document.getElementById('video-info');
const statusContainer = document.getElementById('status-message');
const closeStatusBtn = document.getElementById('close-status');

const API_URL = 'http://127.0.0.1:8010';

let currentVideoData = null;
let selectedVideoFormat = null;
let selectedAudioFormat = null;

// Tab logic
const tabBtns = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');

tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const tab = btn.dataset.tab;

        tabBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        // Reset selections when switching tabs
        selectedVideoFormat = null;
        selectedAudioFormat = null;
        const langSection = document.getElementById('language-selection');
        if (langSection) langSection.classList.add('hidden');
        document.querySelectorAll('.format-card').forEach(c => c.classList.remove('selected'));

        tabContents.forEach(content => {
            if (content.id === `${tab}-options-list`) {
                content.classList.remove('hidden');
            } else {
                content.classList.add('hidden');
            }
        });
    });
});

fetchBtn.addEventListener('click', async () => {
    const url = urlInput.value.trim();
    if (!url) return;

    loading.classList.remove('hidden');
    videoInfo.classList.add('hidden');

    try {
        const response = await fetch(`${API_URL}/info`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url })
        });

        if (!response.ok) throw new Error('Error al obtener información');

        const data = await response.json();
        currentVideoData = data;
        displayVideoInfo(data);
    } catch (error) {
        alert(error.message);
    } finally {
        loading.classList.add('hidden');
    }
});

function displayVideoInfo(data) {
    document.getElementById('title').textContent = data.title;
    document.getElementById('author').textContent = data.author;
    document.getElementById('thumbnail').src = data.thumbnail;
    document.getElementById('duration').textContent = formatDuration(data.duration);

    const videoList = document.getElementById('video-options-list');
    const audioList = document.getElementById('audio-options-list');

    videoList.innerHTML = '';
    audioList.innerHTML = '';

    // Video options
    data.video_options.forEach(opt => {
        const card = createFormatCard(opt, false);
        videoList.appendChild(card);
    });

    // Audio options
    data.audio_options.forEach(opt => {
        const card = createFormatCard(opt, true);
        audioList.appendChild(card);
    });

    // Populate Language List (for video merging)
    const langList = document.getElementById('language-list');
    langList.innerHTML = '';

    // Group audio options by language
    const uniqueLangs = {};
    data.audio_options.forEach(opt => {
        const langName = opt.language || 'Original/Desconocido';
        if (!uniqueLangs[langName]) {
            uniqueLangs[langName] = opt.id;
        }
    });

    Object.entries(uniqueLangs).forEach(([lang, id]) => {
        const btn = document.createElement('div');
        btn.className = 'lang-card';
        btn.textContent = lang;
        btn.addEventListener('click', () => {
            selectedAudioFormat = id;
            document.querySelectorAll('.lang-card').forEach(c => c.classList.remove('selected'));
            btn.classList.add('selected');
        });
        langList.appendChild(btn);
    });

    videoInfo.classList.remove('hidden');
    videoInfo.scrollIntoView({ behavior: 'smooth' });
}

function createFormatCard(opt, isAudioOnlyTab) {
    const card = document.createElement('div');
    card.className = 'format-card';

    const label = isAudioOnlyTab ? opt.bitrate : opt.resolution;
    const size = opt.filesize ? formatBytes(opt.filesize) : 'Tamaño desconocido';

    card.innerHTML = `
        <div class="format-res">${label}</div>
        <div class="format-ext">${opt.extension}</div>
        <div class="format-size">${size}</div>
    `;

    card.addEventListener('click', () => {
        if (isAudioOnlyTab) {
            startDownload(opt.id, null, true);
        } else {
            // Video selection logic
            selectedVideoFormat = opt.id;
            document.querySelectorAll('#video-options-list .format-card').forEach(c => c.classList.remove('selected'));
            card.classList.add('selected');
            document.getElementById('language-selection').classList.remove('hidden');
            document.getElementById('language-selection').scrollIntoView({ behavior: 'smooth' });
        }
    });

    return card;
}

document.getElementById('download-with-lang-btn').addEventListener('click', () => {
    if (!selectedVideoFormat) return alert('Selecciona primero una resolución');
    startDownload(selectedVideoFormat, selectedAudioFormat, false);
});

async function startDownload(videoId, audioId, isAudioOnly) {
    try {
        const response = await fetch(`${API_URL}/download`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                url: currentVideoData.url,
                video_id: videoId,
                audio_id: audioId,
                is_audio_only: isAudioOnly
            })
        });

        if (response.ok) {
            statusContainer.classList.remove('hidden');
            setTimeout(() => statusContainer.classList.add('hidden'), 5000);
        } else {
            throw new Error('Error al iniciar la descarga');
        }
    } catch (error) {
        alert(error.message);
    }
}

closeStatusBtn.addEventListener('click', () => {
    statusContainer.classList.add('hidden');
});

function formatDuration(seconds) {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
}

function formatBytes(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}
