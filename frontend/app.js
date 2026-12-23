/* Клавиатура — Russian ЙЦУКЕН Typing Trainer Frontend */

const KB_ROWS = [
  [
    { code: "Backquote", ru: "ё", shift: "Ё", latin: "`", finger: "lp" },
    { code: "Digit1", ru: "1", shift: "!", latin: "1", finger: "lp" },
    { code: "Digit2", ru: "2", shift: "\"", latin: "2", finger: "lr" },
    { code: "Digit3", ru: "3", shift: "№", latin: "3", finger: "lm" },
    { code: "Digit4", ru: "4", shift: ";", latin: "4", finger: "li" },
    { code: "Digit5", ru: "5", shift: "%", latin: "5", finger: "li" },
    { code: "Digit6", ru: "6", shift: ":", latin: "6", finger: "ri" },
    { code: "Digit7", ru: "7", shift: "?", latin: "7", finger: "ri" },
    { code: "Digit8", ru: "8", shift: "*", latin: "8", finger: "rm" },
    { code: "Digit9", ru: "9", shift: "(", latin: "9", finger: "rr" },
    { code: "Digit0", ru: "0", shift: ")", latin: "0", finger: "rp" },
    { code: "Minus", ru: "-", shift: "_", latin: "-", finger: "rp" },
    { code: "Equal", ru: "=", shift: "+", latin: "=", finger: "rp" },
    { code: "Backspace", label: "⌫", width: "w-175", modifier: true, finger: "rp" },
  ],
  [
    { code: "Tab", label: "Tab", width: "w-150", modifier: true, finger: "lp" },
    { code: "KeyQ", ru: "й", shift: "Й", latin: "Q", finger: "lp" },
    { code: "KeyW", ru: "ц", shift: "Ц", latin: "W", finger: "lr" },
    { code: "KeyE", ru: "у", shift: "У", latin: "E", finger: "lm" },
    { code: "KeyR", ru: "к", shift: "К", latin: "R", finger: "li" },
    { code: "KeyT", ru: "е", shift: "Е", latin: "T", finger: "li" },
    { code: "KeyY", ru: "н", shift: "Н", latin: "Y", finger: "ri" },
    { code: "KeyU", ru: "г", shift: "Г", latin: "U", finger: "ri" },
    { code: "KeyI", ru: "ш", shift: "Ш", latin: "I", finger: "rm" },
    { code: "KeyO", ru: "щ", shift: "Щ", latin: "O", finger: "rr" },
    { code: "KeyP", ru: "з", shift: "З", latin: "P", finger: "rp" },
    { code: "BracketLeft", ru: "х", shift: "Х", latin: "[", finger: "rp" },
    { code: "BracketRight", ru: "ъ", shift: "Ъ", latin: "]", finger: "rp" },
    { code: "Backslash", ru: "\\", shift: "/", latin: "\\", width: "w-125", finger: "rp" },
  ],
  [
    { code: "CapsLock", label: "Caps", width: "w-175", modifier: true, finger: "lp" },
    { code: "KeyA", ru: "ф", shift: "Ф", latin: "A", finger: "lp" },
    { code: "KeyS", ru: "ы", shift: "Ы", latin: "S", finger: "lr" },
    { code: "KeyD", ru: "в", shift: "В", latin: "D", finger: "lm" },
    { code: "KeyF", ru: "а", shift: "А", latin: "F", finger: "li", home: true },
    { code: "KeyG", ru: "п", shift: "П", latin: "G", finger: "li" },
    { code: "KeyH", ru: "р", shift: "Р", latin: "H", finger: "ri" },
    { code: "KeyJ", ru: "о", shift: "О", latin: "J", finger: "ri", home: true },
    { code: "KeyK", ru: "л", shift: "Л", latin: "K", finger: "rm" },
    { code: "KeyL", ru: "д", shift: "Д", latin: "L", finger: "rr" },
    { code: "Semicolon", ru: "ж", shift: "Ж", latin: ";", finger: "rp" },
    { code: "Quote", ru: "э", shift: "Э", latin: "'", finger: "rp" },
    { code: "Enter", label: "Enter", width: "w-200", modifier: true, finger: "rp" },
  ],
  [
    { code: "ShiftLeft", label: "Shift", width: "w-225", modifier: true, finger: "lp" },
    { code: "KeyZ", ru: "я", shift: "Я", latin: "Z", finger: "lp" },
    { code: "KeyX", ru: "ч", shift: "Ч", latin: "X", finger: "lr" },
    { code: "KeyC", ru: "с", shift: "С", latin: "C", finger: "lm" },
    { code: "KeyV", ru: "м", shift: "М", latin: "V", finger: "li" },
    { code: "KeyB", ru: "и", shift: "И", latin: "B", finger: "li" },
    { code: "KeyN", ru: "т", shift: "Т", latin: "N", finger: "ri" },
    { code: "KeyM", ru: "ь", shift: "Ь", latin: "M", finger: "ri" },
    { code: "Comma", ru: "б", shift: "Б", latin: ",", finger: "rm" },
    { code: "Period", ru: "ю", shift: "Ю", latin: ".", finger: "rr" },
    { code: "Slash", ru: ".", shift: ",", latin: "/", finger: "rp" },
    { code: "ShiftRight", label: "Shift", width: "w-275", modifier: true, finger: "rp" },
  ],
  [
    { code: "Space", label: "Пробел (Space)", ru: " ", width: "w-space", finger: "th" },
  ],
];

const FINGER_NAMES = {
  lp: { label: "Left Pinky", color: "#f43f5e", hand: "left" },
  lr: { label: "Left Ring", color: "#f59e0b", hand: "left" },
  lm: { label: "Left Middle", color: "#10b981", hand: "left" },
  li: { label: "Left Index", color: "#38bdf8", hand: "left" },
  ri: { label: "Right Index", color: "#818cf8", hand: "right" },
  rm: { label: "Right Middle", color: "#10b981", hand: "right" },
  rr: { label: "Right Ring", color: "#f59e0b", hand: "right" },
  rp: { label: "Right Pinky", color: "#f43f5e", hand: "right" },
  th: { label: "Thumb", color: "#94a3b8", hand: "thumb" },
};

// Codes that map to Cyrillic letters on standard ЙЦУКЕН
const CYRILLIC_LETTER_CODES = new Set([
  "Backquote",
  "KeyQ", "KeyW", "KeyE", "KeyR", "KeyT", "KeyY", "KeyU", "KeyI", "KeyO", "KeyP", "BracketLeft", "BracketRight",
  "KeyA", "KeyS", "KeyD", "KeyF", "KeyG", "KeyH", "KeyJ", "KeyK", "KeyL", "Semicolon", "Quote",
  "KeyZ", "KeyX", "KeyC", "KeyV", "KeyB", "KeyN", "KeyM", "Comma", "Period",
]);

const CHAR_TO_KEY = {};
const CODE_TO_KEY = {};
for (const row of KB_ROWS) {
  for (const k of row) {
    CODE_TO_KEY[k.code] = k;
    if (k.ru !== undefined) {
      CHAR_TO_KEY[k.ru] = { ...k, needsShift: false };
    }
    if (k.shift !== undefined) {
      CHAR_TO_KEY[k.shift] = { ...k, needsShift: true };
    }
  }
}

const CUSTOM_PRESETS = {
  pushkin: "Мороз и солнце; день чудесный! Ещё ты дремлешь, друг прелестный - пора, красавица, проснись!",
  dialogue: "Добрый день! Мне, пожалуйста, один капучино и круассан. Спасибо большое, отличного вам дня!",
  pangram: "Съешь же ещё этих мягких французских булок, да выпей чаю. В чащах юга жил бы цитрус? Да, но фальшивый экземпляр!",
};

// --- Subtle Web Audio Synth ---
let audioCtx = null;
function playTone(freq, duration, type = "sine", gainVal = 0.04) {
  if (!state.soundEnabled) return;
  try {
    if (!audioCtx) {
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    }
    if (audioCtx.state === "suspended") {
      audioCtx.resume();
    }
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    gain.gain.setValueAtTime(gainVal, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + duration);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + duration);
  } catch (_) {
    // Ignore audio errors when autoplay blocked
  }
}

function playHitSound(streak = 0) {
  // Subtle pitch climb during exam combos
  const freq = Math.min(820, 520 + Math.min(streak, 30) * 8);
  playTone(freq, 0.035, "triangle", 0.024);
}

function playErrorSound() {
  playTone(170, 0.09, "sawtooth", 0.04);
}

function playHeartBreakSound() {
  playTone(190, 0.11, "sawtooth", 0.055);
  setTimeout(() => playTone(125, 0.14, "sawtooth", 0.05), 65);
}

function playBeatPulse(beatIndex) {
  if (!state.soundEnabled || !state.beatEnabled) return;
  if (beatIndex === 0) {
    // Warm downbeat kick
    playTone(115, 0.09, "sine", 0.085);
    playTone(230, 0.03, "triangle", 0.035);
  } else {
    // Crisp offbeat tick
    playTone(760, 0.025, "triangle", 0.022);
  }
}

function playCompleteSound() {
  playTone(523.25, 0.12, "triangle", 0.05);
  setTimeout(() => playTone(659.25, 0.12, "triangle", 0.05), 90);
  setTimeout(() => playTone(783.99, 0.22, "triangle", 0.06), 180);
}

function playVictoryFanfare() {
  playTone(523.25, 0.11, "triangle", 0.06);
  setTimeout(() => playTone(659.25, 0.11, "triangle", 0.06), 95);
  setTimeout(() => playTone(783.99, 0.12, "triangle", 0.065), 190);
  setTimeout(() => playTone(1046.5, 0.30, "triangle", 0.075), 290);
}

function playFailSound() {
  playTone(310, 0.13, "sawtooth", 0.045);
  setTimeout(() => playTone(245, 0.14, "sawtooth", 0.045), 110);
  setTimeout(() => playTone(175, 0.25, "sawtooth", 0.05), 220);
}

// --- App State ---
const state = {
  curriculum: { stages: [], lessons: [] },
  lessonMap: {},
  profiles: [],
  activeProfileId: null,
  dashboard: null,
  currentView: "lessons",
  showLatin: localStorage.getItem("klaviatura_latin") !== "false",
  soundEnabled: localStorage.getItem("klaviatura_sound") !== "false",
  beatEnabled: localStorage.getItem("klaviatura_beat") !== "false",
  layoutAlertVisible: false,

  // Active typing session
  arena: {
    mode: "lesson", // "lesson" | "weak-keys" | "custom"
    lessonId: null,
    lessonTitle: "",
    lessonMeta: "",
    lessonTip: "",
    exercises: [],
    exam: null,
    isExam: false,
    exerciseIndex: 0,
    completedExercises: new Set(),
    examPassedPreviously: false,
    text: "",
    cursor: 0,
    hadErrorAtCursor: false,
    erroredIndices: new Set(),
    totalKeystrokes: 0,
    errors: 0,
    streak: 0,
    maxStreak: 0,
    startedAt: null,
    finished: false,
    timerId: null,
    beatTimerId: null,
    rafId: null,
    beatIndex: 0,
    bpm: 90,
    timeBudgetSec: 30,
    keyStats: {},
    exerciseResults: [],
  },
};

// --- API Helper ---
async function api(path, options = {}) {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.detail || `Request failed (${res.status})`);
  }
  return data;
}

// --- Initialization ---
async function init() {
  buildVisualKeyboard();
  bindEvents();
  syncToggleButtons();

  const [curr, profData] = await Promise.all([
    api("/api/curriculum"),
    api("/api/profiles"),
  ]);

  state.curriculum = curr;
  state.lessonMap = Object.fromEntries(curr.lessons.map((l) => [l.id, l]));
  state.profiles = profData.profiles;

  if (state.profiles.length === 0) {
    openProfileModal(true);
  } else {
    const savedId = Number(localStorage.getItem("klaviatura_profile_id"));
    const match = state.profiles.find((p) => p.id === savedId) || state.profiles[0];
    await selectProfile(match.id);
  }
}

async function selectProfile(profileId) {
  state.activeProfileId = profileId;
  localStorage.setItem("klaviatura_profile_id", String(profileId));
  state.dashboard = await api(`/api/profiles/${profileId}/dashboard`);
  renderProfileHeader();
  renderLessonsView();
  renderStatsView();
  await refreshPracticeWeakKeys();
}

async function reloadProfiles() {
  const data = await api("/api/profiles");
  state.profiles = data.profiles;
  renderProfileHeader();
}

// --- Rendering: Header & Profiles ---
function renderProfileHeader() {
  const active = state.dashboard?.profile;
  const nameEl = document.getElementById("profileName");
  const avatarEl = document.getElementById("profileAvatar");
  if (active) {
    nameEl.textContent = active.name;
    avatarEl.textContent = active.name.slice(0, 1).toUpperCase();
  } else {
    nameEl.textContent = "Select Profile";
    avatarEl.textContent = "?";
  }

  const listEl = document.getElementById("profileList");
  listEl.innerHTML = "";
  for (const p of state.profiles) {
    const item = document.createElement("div");
    item.className = "profile-item" + (p.id === state.activeProfileId ? " active" : "");

    const label = document.createElement("span");
    label.textContent = p.name;
    item.appendChild(label);

    if (state.profiles.length > 1) {
      const del = document.createElement("button");
      del.className = "profile-delete-btn";
      del.title = `Delete profile ${p.name}`;
      del.textContent = "×";
      del.addEventListener("click", async (e) => {
        e.stopPropagation();
        if (!confirm(`Delete profile "${p.name}" and all its progress?`)) return;
        await api(`/api/profiles/${p.id}`, { method: "DELETE" });
        await reloadProfiles();
        if (p.id === state.activeProfileId) {
          if (state.profiles.length > 0) {
            await selectProfile(state.profiles[0].id);
          } else {
            state.activeProfileId = null;
            state.dashboard = null;
            openProfileModal(true);
          }
        }
      });
      item.appendChild(del);
    }

    item.addEventListener("click", async () => {
      document.getElementById("profileDropdown").classList.add("hidden");
      if (p.id !== state.activeProfileId) {
        stopArenaTimer();
        await selectProfile(p.id);
        switchView("lessons");
      }
    });
    listEl.appendChild(item);
  }
}

function openProfileModal(isFirstRun = false) {
  const modal = document.getElementById("profileModal");
  const title = document.getElementById("profileModalTitle");
  const cancelBtn = document.getElementById("cancelProfileModalBtn");
  const errEl = document.getElementById("profileFormError");
  const input = document.getElementById("profileNameInput");

  title.textContent = isFirstRun ? "Welcome! Create Your Profile" : "New Learner Profile";
  cancelBtn.classList.toggle("hidden", isFirstRun);
  errEl.classList.add("hidden");
  input.value = "";
  modal.classList.remove("hidden");
  setTimeout(() => input.focus(), 40);
}

// --- Rendering: Views ---
function switchView(viewName) {
  state.currentView = viewName;
  if (viewName !== "arena") {
    stopArenaTimer();
  }
  document.querySelectorAll(".view").forEach((el) => el.classList.remove("active"));
  document.getElementById(`view-${viewName}`).classList.add("active");

  document.querySelectorAll(".nav-tab").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === viewName);
  });

  if (viewName === "lessons") renderLessonsView();
  if (viewName === "stats") renderStatsView();
  if (viewName === "practice") refreshPracticeWeakKeys();
}

// --- Rendering: Lessons Roadmap ---
function renderLessonsView() {
  if (!state.dashboard) return;
  const { profile, progress, summary } = state.dashboard;

  // Resume banner
  const resumeLessonId = profile.current_lesson_id || state.curriculum.lessons[0]?.id;
  const resumeLesson = state.lessonMap[resumeLessonId] || state.curriculum.lessons[0];
  const resumeExIdx = Math.min(
    profile.current_exercise_index || 0,
    resumeLesson.exercises.length
  );
  const resumeIsExam = resumeExIdx === resumeLesson.exercises.length;

  const banner = document.getElementById("resumeBanner");
  banner.classList.remove("hidden");
  document.getElementById("resumeTitle").textContent =
    `Lesson ${resumeLesson.number}: ${resumeLesson.title} (${resumeLesson.ru_title})`;
  const stageObj = state.curriculum.stages.find((s) => s.id === resumeLesson.stage_id);
  document.getElementById("resumeMeta").textContent = resumeIsExam
    ? `⚡ Ready for Graduating Rhythm Exam (${resumeLesson.exam.min_wpm} WPM · ${resumeLesson.exam.max_errors} max errors) · ${stageObj ? stageObj.title : ""}`
    : `Exercise ${resumeExIdx + 1} of ${resumeLesson.exercises.length} · ${stageObj ? stageObj.title : ""}`;

  const pct = Math.round((summary.completed_lessons / Math.max(1, summary.total_lessons)) * 100);
  document.getElementById("overallProgressText").textContent =
    `${summary.completed_lessons} / ${summary.total_lessons} graduated (${pct}%)`;
  document.getElementById("overallProgressBar").style.width = `${pct}%`;

  const resumeBtn = document.getElementById("resumeBtn");
  resumeBtn.textContent = resumeIsExam ? "Launch Rhythm Exam ⚡" : "Resume Lesson →";
  resumeBtn.onclick = () => startLesson(resumeLesson.id, resumeExIdx);

  // Stages
  const container = document.getElementById("stagesContainer");
  container.innerHTML = "";

  for (const stage of state.curriculum.stages) {
    const stageLessons = state.curriculum.lessons.filter((l) => l.stage_id === stage.id);
    const sec = document.createElement("div");
    sec.className = "stage-section";

    sec.innerHTML = `
      <div class="stage-header">
        <div>
          <span class="stage-title">${stage.title}</span>
          <span class="stage-ru">${stage.ru_title}</span>
        </div>
        <span class="stage-desc">${stage.description}</span>
      </div>
      <div class="lessons-grid"></div>
    `;

    const grid = sec.querySelector(".lessons-grid");
    for (const lesson of stageLessons) {
      const prog = progress[lesson.id];
      const isCurrent = lesson.id === resumeLesson.id;
      const isCompleted = Boolean(prog?.completed);
      const isExamPassed = Boolean(prog?.exam_passed);
      const stars = prog?.stars || 0;
      const exIdx = prog?.exercise_index || 0;

      const card = document.createElement("div");
      card.className = "lesson-card" + (isCurrent ? " is-current" : "") + (isCompleted ? " is-completed" : "");

      const starsHtml = [1, 2, 3]
        .map((n) => (n <= stars ? "★" : '<span class="star-empty">★</span>'))
        .join("");

      const keysHtml = lesson.new_keys.length
        ? lesson.new_keys.map((k) => `<span class="key-badge">${escapeHtml(k)}</span>`).join("")
        : `<span class="key-badge">Full Keyboard</span>`;

      let statusPill = `<span class="status-pill status-new">${lesson.exercises.length} drills + Exam</span>`;
      if (isExamPassed) {
        statusPill = `<span class="status-pill status-done">Graduated ✓</span>`;
      } else if (isCompleted || exIdx >= lesson.exercises.length) {
        statusPill = `<span class="status-pill status-exam-ready">Exam Ready ⚡</span>`;
      } else if (isCurrent && exIdx > 0) {
        statusPill = `<span class="status-pill status-progress">Ex ${exIdx + 1}/${lesson.exercises.length}</span>`;
      } else if (isCurrent) {
        statusPill = `<span class="status-pill status-progress">Current</span>`;
      }

      const bestText = prog && prog.best_wpm > 0
        ? `${prog.best_wpm} WPM · ${prog.best_accuracy}%`
        : `⚡ Exam: ${lesson.exam.min_wpm} WPM · ${lesson.exam.max_errors}♥`;

      card.innerHTML = `
        <div class="lesson-card-top">
          <div>
            <div class="lesson-num">Lesson ${lesson.number}</div>
            <div class="lesson-name">${escapeHtml(lesson.title)}</div>
            <div class="lesson-ru">${escapeHtml(lesson.ru_title)}</div>
          </div>
          <div class="lesson-stars" aria-label="${stars} of 3 stars">${starsHtml}</div>
        </div>
        <div class="new-keys-row">
          ${keysHtml}
          <button type="button" class="lesson-exam-btn" title="Jump straight to this lesson's Rhythm Exam">
            ⚡ ${isExamPassed ? "Replay Exam" : "Exam"} · ${lesson.exam.min_wpm} WPM · ${lesson.exam.max_errors}♥
          </button>
          <button type="button" class="lesson-lb-btn" title="View Top 10 leaderboard for this lesson's exam">
            🏆 Top 10
          </button>
        </div>
        <div class="lesson-card-footer">
          <span>${bestText}</span>
          ${statusPill}
        </div>
      `;

      card.querySelector(".lesson-exam-btn").addEventListener("click", (e) => {
        e.stopPropagation();
        startLesson(lesson.id, lesson.exercises.length);
      });

      card.querySelector(".lesson-lb-btn").addEventListener("click", (e) => {
        e.stopPropagation();
        openLessonLeaderboardModal(lesson.id);
      });

      card.addEventListener("click", () => {
        const startIdx = !isCompleted && prog?.exercise_index !== undefined ? prog.exercise_index : 0;
        startLesson(lesson.id, startIdx);
      });

      grid.appendChild(card);
    }

    container.appendChild(sec);
  }
}

// --- Typing Arena ---
async function startLesson(lessonId, exerciseIndex = 0) {
  const lesson = state.lessonMap[lessonId];
  if (!lesson) return;
  const stage = state.curriculum.stages.find((s) => s.id === lesson.stage_id);
  const prog = state.dashboard?.progress?.[lesson.id];
  const clampedIdx = Math.max(0, Math.min(exerciseIndex, lesson.exercises.length));

  state.arena = {
    mode: "lesson",
    lessonId: lesson.id,
    lessonTitle: lesson.title,
    lessonMeta: `Lesson ${lesson.number} · ${stage ? stage.title : ""}`,
    lessonTip: lesson.tip || lesson.description,
    exercises: lesson.exercises,
    exam: lesson.exam,
    isExam: clampedIdx === lesson.exercises.length,
    exerciseIndex: clampedIdx,
    completedExercises: new Set(Array.from({ length: Math.min(clampedIdx, lesson.exercises.length) }, (_, i) => i)),
    examPassedPreviously: Boolean(prog?.exam_passed),
    text: "",
    cursor: 0,
    hadErrorAtCursor: false,
    erroredIndices: new Set(),
    totalKeystrokes: 0,
    errors: 0,
    streak: 0,
    maxStreak: 0,
    startedAt: null,
    finished: false,
    timerId: null,
    beatTimerId: null,
    rafId: null,
    beatIndex: 0,
    bpm: 90,
    timeBudgetSec: 30,
    keyStats: {},
    exerciseResults: [],
  };

  if (state.activeProfileId) {
    api(`/api/profiles/${state.activeProfileId}/checkpoint`, {
      method: "PUT",
      body: JSON.stringify({ lesson_id: lesson.id, exercise_index: state.arena.exerciseIndex }),
    }).then((res) => {
      if (state.dashboard && res.profile) {
        state.dashboard.profile = res.profile;
      }
    }).catch(() => {});
  }

  switchView("arena");
  loadCurrentExercise();
}

function startCustomOrDrill({ mode, id, title, meta, tip, exercises }) {
  state.arena = {
    mode,
    lessonId: id,
    lessonTitle: title,
    lessonMeta: meta,
    lessonTip: tip,
    exercises,
    exam: null,
    isExam: false,
    exerciseIndex: 0,
    completedExercises: new Set(),
    examPassedPreviously: false,
    text: "",
    cursor: 0,
    hadErrorAtCursor: false,
    erroredIndices: new Set(),
    totalKeystrokes: 0,
    errors: 0,
    streak: 0,
    maxStreak: 0,
    startedAt: null,
    finished: false,
    timerId: null,
    beatTimerId: null,
    rafId: null,
    beatIndex: 0,
    bpm: 90,
    timeBudgetSec: 30,
    keyStats: {},
    exerciseResults: [],
  };
  switchView("arena");
  loadCurrentExercise();
}

function loadCurrentExercise() {
  stopArenaTimer();
  const a = state.arena;
  a.isExam = Boolean(a.mode === "lesson" && a.exam && a.exerciseIndex === a.exercises.length);

  const ex = a.isExam ? a.exam : a.exercises[a.exerciseIndex];

  a.text = ex.text;
  a.cursor = 0;
  a.hadErrorAtCursor = false;
  a.erroredIndices = new Set();
  a.totalKeystrokes = 0;
  a.errors = 0;
  a.streak = 0;
  a.maxStreak = 0;
  a.startedAt = null;
  a.finished = false;
  a.beatIndex = 0;
  a.keyStats = {};

  const standardStrip = document.getElementById("standardMetricsStrip");
  const examHud = document.getElementById("examHud");
  const typingCard = document.getElementById("typingCard");
  const compCard = document.getElementById("completionCard");

  compCard.classList.add("hidden");
  compCard.classList.remove("exam-failed", "exam-passed");
  typingCard.classList.remove("hidden", "exam-mode", "beat-hit", "exam-danger");
  document.getElementById("capsAlert").classList.add("hidden");

  document.getElementById("arenaLessonMeta").textContent = a.isExam
    ? `${a.lessonMeta} · ⚡ GRADUATING RHYTHM EXAM`
    : a.lessonMeta;
  document.getElementById("arenaLessonTitle").textContent = a.lessonTitle;

  const arenaLbBtn = document.getElementById("arenaLeaderboardBtn");
  arenaLbBtn.classList.toggle("hidden", !(a.mode === "lesson" && a.exam));

  if (a.isExam) {
    standardStrip.classList.add("hidden");
    examHud.classList.remove("hidden", "in-danger", "beat-pulse");
    typingCard.classList.add("exam-mode");

    // Calculate musical BPM & exact time budget for the WPM gate
    a.bpm = Math.round(Math.min(132, Math.max(76, a.exam.min_wpm * 3.8)));
    a.timeBudgetSec = (12 * a.text.length) / a.exam.min_wpm;

    document.getElementById("arenaExerciseTitle").textContent = `⚡ ${a.exam.title}`;
    document.getElementById("arenaLessonTip").textContent =
      `Finish ahead of the Beat Ghost (≥ ${a.exam.min_wpm} WPM) with at most ${a.exam.max_errors} mistakes to graduate!`;
    document.getElementById("typingFocusHint").textContent =
      "Beat drops on your first Russian letter — stay ahead of the Beat Ghost!";

    setupExamHudInitial();
  } else {
    standardStrip.classList.remove("hidden");
    examHud.classList.add("hidden");
    document.getElementById("arenaExerciseTitle").textContent =
      `Exercise ${a.exerciseIndex + 1} of ${a.exercises.length}: ${ex.title}`;
    document.getElementById("arenaLessonTip").textContent = a.lessonTip;
    document.getElementById("typingFocusHint").textContent =
      "Start typing in Russian on your keyboard (click here if unfocused)";
  }

  renderExerciseStepper();
  renderTypingText();
  updateLiveMetrics();
  highlightNextKey();

  typingCard.focus();
}

function setupExamHudInitial() {
  const a = state.arena;
  document.getElementById("examBpmLabel").textContent = `${a.bpm} BPM`;
  document.getElementById("examTargetWpm").textContent = String(a.exam.min_wpm);
  document.getElementById("examLiveWpm").textContent = "0";
  document.getElementById("examLiveWpm").parentElement.classList.remove("ahead", "behind");
  document.getElementById("toggleBeatBtn").textContent = state.beatEnabled ? "🎵 Beat: ON" : "🔇 Beat: OFF";

  document.querySelectorAll(".beat-led").forEach((el) => el.classList.remove("lit", "downbeat"));

  document.getElementById("raceGhostFill").style.width = "0%";
  document.getElementById("racePlayerFill").style.width = "0%";
  document.getElementById("raceGhostMarker").style.left = "0%";
  document.getElementById("racePlayerMarker").style.left = "0%";

  const statusEl = document.getElementById("raceStatusText");
  statusEl.textContent = "⚡ Type the first Russian letter to drop the beat!";
  statusEl.className = "race-status";
  document.getElementById("raceTimeLeft").textContent = `${a.timeBudgetSec.toFixed(1)}s budget`;

  a._lastGatesRender = 0;
  updateExamGatesBar(0, 100);
  updateExamHearts(false);
  updateExamCombo();
}

function getExamTiers(exam) {
  return [
    {
      stars: 1,
      starsText: "★",
      name: "Pass",
      minWpm: exam.min_wpm,
      maxErr: exam.max_errors,
      minAcc: 0,
    },
    {
      stars: 2,
      starsText: "★★",
      name: "Proficient",
      minWpm: exam.star2_wpm,
      maxErr: Math.max(1, exam.max_errors - 1),
      minAcc: 93,
    },
    {
      stars: 3,
      starsText: "★★★",
      name: "Mastery",
      minWpm: exam.star3_wpm,
      maxErr: 1,
      minAcc: 97,
    },
  ];
}

function updateExamGatesBar(liveWpm = 0, liveAcc = 100) {
  const a = state.arena;
  if (!a.isExam || !a.exam) return;

  const tiers = getExamTiers(a.exam);
  const prog = state.dashboard?.progress?.[a.lessonId];
  const savedStars = prog?.exam_passed ? (prog.stars || 0) : 0;

  // Before typing starts, highlight the player's next personal star target
  if (!a.startedAt) {
    const targetStars = Math.min(3, savedStars + 1);
    document.getElementById("examGatesBar").innerHTML = tiers
      .map((t) => {
        const isDone = savedStars >= t.stars;
        const isNext = savedStars < 3 && t.stars === targetStars;
        const cls = isNext ? "tier-next" : isDone ? "tier-achieved" : "";
        const accPart = t.minAcc > 0 ? ` · ≥${t.minAcc}%` : "";
        const badge = isNext
          ? `<span class="tier-tag">Next Goal</span>`
          : isDone
            ? `<span class="tier-tag">✓</span>`
            : "";
        return `
          <span class="gate-chip ${cls}">
            <strong>${t.starsText} ${t.name}:</strong> ≥${t.minWpm} WPM · ≤${t.maxErr} err${accPart}
            ${badge}
          </span>
        `;
      })
      .join("");
    return;
  }

  // While typing, highlight live achieved tiers, next reachable target with live gap, and error-locked tiers
  let markedNext = false;
  document.getElementById("examGatesBar").innerHTML = tiers
    .map((t) => {
      const errLocked = a.errors > t.maxErr;
      const met = !errLocked && liveWpm >= t.minWpm && liveAcc >= t.minAcc;
      let cls = "";
      let badge = "";
      if (errLocked) {
        cls = "tier-locked";
      } else if (met) {
        cls = "tier-achieved";
        badge = `<span class="tier-tag">✓ On Pace</span>`;
      } else if (!markedNext) {
        markedNext = true;
        cls = "tier-next";
        const wpmGap = Math.ceil(t.minWpm - liveWpm);
        const accGap = Math.ceil(t.minAcc - liveAcc);
        if (wpmGap > 0) badge = `<span class="tier-tag">+${wpmGap} WPM</span>`;
        else if (accGap > 0) badge = `<span class="tier-tag">+${accGap}% acc</span>`;
        else badge = `<span class="tier-tag">Next</span>`;
      }
      const accPart = t.minAcc > 0 ? ` · ≥${t.minAcc}%` : "";
      return `
        <span class="gate-chip ${cls}">
          <strong>${t.starsText} ${t.name}:</strong> ≥${t.minWpm} WPM · ≤${t.maxErr} err${accPart}
          ${badge}
        </span>
      `;
    })
    .join("");
}

function updateExamHearts(shake = false) {
  const a = state.arena;
  if (!a.isExam) return;
  const maxErr = a.exam.max_errors;
  const remaining = Math.max(0, maxErr - a.errors);
  const heartsEl = document.getElementById("examHearts");
  const textEl = document.getElementById("examHeartsText");

  heartsEl.innerHTML = Array.from({ length: maxErr }, (_, i) =>
    i < remaining ? "♥" : '<span class="heart-lost">♡</span>'
  ).join(" ");

  if (shake) {
    heartsEl.classList.remove("heart-shake");
    void heartsEl.offsetWidth;
    heartsEl.classList.add("heart-shake");
  }

  if (a.errors > maxErr) {
    textEl.textContent = "SHATTERED!";
    textEl.className = "exam-hearts-text last-chance";
  } else if (remaining === 0) {
    textEl.textContent = "Last chance!";
    textEl.className = "exam-hearts-text last-chance";
  } else {
    textEl.textContent = `${remaining} left`;
    textEl.className = "exam-hearts-text";
  }
}

function updateExamCombo() {
  const a = state.arena;
  if (!a.isExam) return;
  const comboEl = document.getElementById("examCombo");
  let mult = "x1";
  let cls = "exam-combo";
  if (a.streak >= 35) {
    mult = "x4 FEVER!";
    cls += " combo-fever";
  } else if (a.streak >= 20) {
    mult = "x3";
    cls += " combo-hot";
  } else if (a.streak >= 10) {
    mult = "x2";
    cls += " combo-hot";
  }
  comboEl.className = cls;
  comboEl.innerHTML = `🔥 ${a.streak} <span class="combo-mult">${mult}</span>`;
}

function triggerBeatVisual(beatIdx) {
  const leds = document.querySelectorAll(".beat-led");
  leds.forEach((led, idx) => {
    led.classList.toggle("lit", idx === beatIdx);
    led.classList.toggle("downbeat", idx === beatIdx && beatIdx === 0);
  });

  const hud = document.getElementById("examHud");
  const card = document.getElementById("typingCard");
  if (beatIdx === 0) {
    hud.classList.add("beat-pulse");
    card.classList.add("beat-hit");
    setTimeout(() => {
      hud.classList.remove("beat-pulse");
      card.classList.remove("beat-hit");
    }, 150);
  }
  playBeatPulse(beatIdx);
}

function startExamEngine() {
  const a = state.arena;
  if (!a.isExam) return;

  // Immediate beat drop on first keystroke
  a.beatIndex = 0;
  triggerBeatVisual(0);

  const beatMs = Math.round(60000 / a.bpm);
  a.beatTimerId = setInterval(() => {
    if (a.finished) return;
    a.beatIndex = (a.beatIndex + 1) % 4;
    triggerBeatVisual(a.beatIndex);
  }, beatMs);

  const tick = () => {
    if (a.finished || !a.isExam || !a.startedAt) return;
    const elapsedSec = (Date.now() - a.startedAt) / 1000;
    const ghostPct = Math.min(100, (elapsedSec / a.timeBudgetSec) * 100);
    const playerPct = a.text.length > 0 ? Math.min(100, (a.cursor / a.text.length) * 100) : 0;
    const remainingSec = Math.max(0, a.timeBudgetSec - elapsedSec);

    document.getElementById("raceGhostFill").style.width = `${ghostPct}%`;
    document.getElementById("raceGhostMarker").style.left = `${ghostPct}%`;
    document.getElementById("racePlayerFill").style.width = `${playerPct}%`;
    document.getElementById("racePlayerMarker").style.left = `${playerPct}%`;
    document.getElementById("raceTimeLeft").textContent = `${remainingSec.toFixed(1)}s left`;

    // Live WPM & Lead/Behind status
    const elapsedMin = Math.max(elapsedSec / 60, 0.01);
    const liveWpm = a.cursor > 0 ? Math.round((a.cursor / 5) / elapsedMin) : 0;
    const liveAcc = a.totalKeystrokes > 0
      ? Math.max(0, Math.round(((a.totalKeystrokes - a.errors) / a.totalKeystrokes) * 100))
      : 100;
    const wpmEl = document.getElementById("examLiveWpm");
    wpmEl.textContent = String(liveWpm);
    const paceBox = wpmEl.parentElement;

    const nowMs = Date.now();
    if (!a._lastGatesRender || nowMs - a._lastGatesRender > 220) {
      a._lastGatesRender = nowMs;
      updateExamGatesBar(liveWpm, liveAcc);
    }

    const ghostChars = (ghostPct / 100) * a.text.length;
    const deltaChars = Math.round(a.cursor - ghostChars);
    const statusEl = document.getElementById("raceStatusText");
    const hud = document.getElementById("examHud");
    const card = document.getElementById("typingCard");

    if (deltaChars >= 2) {
      statusEl.textContent = `🚀 Ahead of the beat (+${deltaChars} chars)! Keep the groove!`;
      statusEl.className = "race-status ahead";
      paceBox.classList.add("ahead");
      paceBox.classList.remove("behind");
      hud.classList.remove("in-danger");
      card.classList.remove("exam-danger");
    } else if (deltaChars <= -2) {
      statusEl.textContent = `⚠️ Behind the beat (${deltaChars} chars) — speed up!`;
      statusEl.className = "race-status behind";
      paceBox.classList.add("behind");
      paceBox.classList.remove("ahead");
      hud.classList.add("in-danger");
      card.classList.add("exam-danger");
    } else {
      statusEl.textContent = "⚡ Riding right on the beat!";
      statusEl.className = "race-status";
      paceBox.classList.remove("ahead", "behind");
      hud.classList.remove("in-danger");
      card.classList.remove("exam-danger");
    }

    // Beat Ghost crossed the finish line before player finished!
    if (elapsedSec >= a.timeBudgetSec && a.cursor < a.text.length) {
      finishCurrentExercise(false, "beat");
      return;
    }

    a.rafId = requestAnimationFrame(tick);
  };

  a.rafId = requestAnimationFrame(tick);
}

function renderExerciseStepper() {
  const a = state.arena;
  const stepper = document.getElementById("exerciseStepper");
  stepper.innerHTML = "";
  a.exercises.forEach((_, idx) => {
    const btn = document.createElement("button");
    btn.className = "step-pill"
      + (idx === a.exerciseIndex ? " active" : "")
      + (a.completedExercises.has(idx) ? " done" : "");
    btn.textContent = String(idx + 1);
    btn.title = `Jump to Exercise ${idx + 1}`;
    btn.addEventListener("click", () => {
      a.exerciseIndex = idx;
      if (a.mode === "lesson" && state.activeProfileId) {
        api(`/api/profiles/${state.activeProfileId}/checkpoint`, {
          method: "PUT",
          body: JSON.stringify({ lesson_id: a.lessonId, exercise_index: idx }),
        }).catch(() => {});
      }
      loadCurrentExercise();
    });
    stepper.appendChild(btn);
  });

  // Graduating Rhythm Exam pill for curriculum lessons
  if (a.mode === "lesson" && a.exam) {
    const examIdx = a.exercises.length;
    const examBtn = document.createElement("button");
    examBtn.className = "step-pill exam-pill"
      + (a.exerciseIndex === examIdx ? " active" : "")
      + (a.examPassedPreviously ? " done" : "");
    examBtn.textContent = a.examPassedPreviously ? "★ Exam ✓" : "⚡ Exam";
    examBtn.title = `Graduating Rhythm Exam (${a.exam.min_wpm} WPM · max ${a.exam.max_errors} errors)`;
    examBtn.addEventListener("click", () => {
      a.exerciseIndex = examIdx;
      if (state.activeProfileId) {
        api(`/api/profiles/${state.activeProfileId}/checkpoint`, {
          method: "PUT",
          body: JSON.stringify({ lesson_id: a.lessonId, exercise_index: examIdx }),
        }).catch(() => {});
      }
      loadCurrentExercise();
    });
    stepper.appendChild(examBtn);
  }
}

function renderTypingText() {
  const a = state.arena;
  const el = document.getElementById("typingText");
  const frag = document.createDocumentFragment();
  for (let i = 0; i < a.text.length; i++) {
    const ch = a.text[i];
    const span = document.createElement("span");
    span.className = "ch";
    if (i < a.cursor) {
      span.classList.add(a.erroredIndices.has(i) ? "done-had-err" : "done");
      span.textContent = ch;
    } else if (i === a.cursor) {
      span.classList.add("current");
      if (ch === " ") {
        span.classList.add("space-ch");
        span.textContent = "␣";
      } else {
        span.textContent = ch;
      }
    } else {
      span.classList.add("upcoming");
      span.textContent = ch;
    }
    frag.appendChild(span);
  }
  el.innerHTML = "";
  el.appendChild(frag);
}

function updateLiveMetrics() {
  const a = state.arena;
  const elapsedMin = a.startedAt ? Math.max((Date.now() - a.startedAt) / 60000, 0.01) : 0;
  const wpm = a.startedAt && a.cursor > 0 ? Math.round((a.cursor / 5) / elapsedMin) : 0;
  const acc = a.totalKeystrokes > 0
    ? Math.max(0, Math.round(((a.totalKeystrokes - a.errors) / a.totalKeystrokes) * 100))
    : 100;
  const pct = a.text.length > 0 ? Math.round((a.cursor / a.text.length) * 100) : 0;

  document.getElementById("liveWpm").textContent = String(wpm);
  document.getElementById("liveAccuracy").textContent = `${acc}%`;
  document.getElementById("liveErrors").textContent = String(a.errors);
  document.getElementById("exerciseProgressFill").style.width = `${pct}%`;
}

function startArenaTimer() {
  stopArenaTimer();
  state.arena.timerId = setInterval(updateLiveMetrics, 250);
}

function stopArenaTimer() {
  if (state.arena.timerId) {
    clearInterval(state.arena.timerId);
    state.arena.timerId = null;
  }
  if (state.arena.beatTimerId) {
    clearInterval(state.arena.beatTimerId);
    state.arena.beatTimerId = null;
  }
  if (state.arena.rafId) {
    cancelAnimationFrame(state.arena.rafId);
    state.arena.rafId = null;
  }
}

// --- OS Russian Keyboard Detection & Key Handling ---
function isCyrillic(str) {
  return /^[а-яёА-ЯЁ]$/.test(str);
}

function isNonRussianLayoutKey(e, expected) {
  if (e.key.length !== 1) return false;
  // If user produced a Cyrillic character, OS layout IS Russian!
  if (isCyrillic(e.key)) return false;

  const expectedIsCyrillic = isCyrillic(expected);
  // Expecting a Russian letter, but user typed a Latin letter or a punctuation key that maps to Russian letters (; ' [ ] , . `)
  if (expectedIsCyrillic) {
    if (/^[a-zA-Z]$/.test(e.key)) return true;
    if (CYRILLIC_LETTER_CODES.has(e.code)) return true;
  }

  // Expecting Russian № (Shift+3) and user typed # (English Shift+3)
  if (expected === "№" && e.key === "#") return true;

  // Expecting period/comma on PC Russian Slash key, and user typed '/' or '?' on Slash
  if ((expected === "." || expected === ",") && e.code === "Slash" && (e.key === "/" || e.key === "?")) {
    return true;
  }

  return false;
}

function showLayoutAlert(typedKey, expectedChar) {
  state.layoutAlertVisible = true;
  const alertEl = document.getElementById("layoutAlert");
  const detailEl = document.getElementById("layoutAlertDetail");
  detailEl.textContent = `Detected non-Russian input ("${typedKey}" instead of "${expectedChar}"). Switch your OS input language to Russian (ЙЦУКЕН). This keystroke was not counted as an error.`;
  alertEl.classList.remove("hidden");
  document.getElementById("layoutOkToast").classList.add("hidden");
}

function clearLayoutAlertWithToast() {
  if (!state.layoutAlertVisible) return;
  state.layoutAlertVisible = false;
  document.getElementById("layoutAlert").classList.add("hidden");
  const toast = document.getElementById("layoutOkToast");
  toast.classList.remove("hidden");
  setTimeout(() => toast.classList.add("hidden"), 2200);
}

function handleArenaKeydown(e) {
  if (!document.getElementById("leaderboardModal").classList.contains("hidden")) {
    if (e.key === "Escape") {
      document.getElementById("leaderboardModal").classList.add("hidden");
    }
    return;
  }
  if (state.currentView !== "arena") return;
  if (!document.getElementById("profileModal").classList.contains("hidden")) return;

  const a = state.arena;

  // When exercise is complete, Enter advances
  if (a.finished) {
    if (e.key === "Enter") {
      e.preventDefault();
      document.getElementById("compNextBtn").click();
    }
    return;
  }

  // Ignore modifier shortcuts & control keys
  if (e.ctrlKey || e.altKey || e.metaKey) return;
  const ignored = new Set([
    "Shift", "Control", "Alt", "Meta", "CapsLock", "Tab",
    "Escape", "ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
    "Home", "End", "PageUp", "PageDown", "Insert", "Delete", "Dead", "Unidentified",
  ]);
  if (ignored.has(e.key) || e.key.startsWith("F") && e.key.length > 1) return;

  if (e.key === "Backspace") {
    e.preventDefault();
    return;
  }

  if (e.key.length !== 1) return;
  e.preventDefault();

  const expected = a.text[a.cursor];
  if (expected === undefined) return;

  // 1. Check OS keyboard layout mismatch BEFORE penalizing
  if (isNonRussianLayoutKey(e, expected)) {
    showLayoutAlert(e.key, expected);
    flashKeyFeedback(e.code, false);
    return;
  }

  // If Cyrillic arrived while warning was visible, clear warning!
  if (isCyrillic(e.key)) {
    clearLayoutAlertWithToast();
  }

  // 2. Check Caps Lock mismatch (same Cyrillic letter, wrong case due to CapsLock)
  const capsOn = e.getModifierState && e.getModifierState("CapsLock");
  const capsAlert = document.getElementById("capsAlert");
  if (capsOn && isCyrillic(e.key) && e.key.toLowerCase() === expected.toLowerCase() && e.key !== expected) {
    capsAlert.classList.remove("hidden");
    flashKeyFeedback(e.code, false);
    playErrorSound();
    return;
  } else {
    capsAlert.classList.add("hidden");
  }

  // Start timer (and beat engine in exam mode) on first valid typing attempt
  if (!a.startedAt) {
    a.startedAt = Date.now();
    if (a.isExam) {
      startExamEngine();
    } else {
      startArenaTimer();
    }
  }

  a.totalKeystrokes += 1;
  const normExpected = expected.toLowerCase();
  if (!a.keyStats[normExpected]) {
    a.keyStats[normExpected] = { hits: 0, misses: 0 };
  }

  if (e.key === expected) {
    a.keyStats[normExpected].hits += 1;
    a.cursor += 1;
    a.hadErrorAtCursor = false;
    a.streak += 1;
    if (a.streak > a.maxStreak) a.maxStreak = a.streak;
    flashKeyFeedback(e.code, true);
    playHitSound(a.isExam ? a.streak : 0);
    renderTypingText();
    updateLiveMetrics();
    if (a.isExam) {
      updateExamCombo();
      const playerPct = Math.min(100, (a.cursor / a.text.length) * 100);
      document.getElementById("racePlayerFill").style.width = `${playerPct}%`;
      document.getElementById("racePlayerMarker").style.left = `${playerPct}%`;
    }

    if (a.cursor >= a.text.length) {
      finishCurrentExercise(true, null);
    } else {
      highlightNextKey();
    }
  } else {
    a.errors += 1;
    a.streak = 0;
    a.erroredIndices.add(a.cursor);
    if (!a.hadErrorAtCursor) {
      a.keyStats[normExpected].misses += 1;
      a.hadErrorAtCursor = true;
    }
    flashKeyFeedback(e.code, false);

    if (a.isExam) {
      playHeartBreakSound();
      updateExamHearts(true);
      updateExamCombo();
    } else {
      playErrorSound();
    }

    const curEl = document.querySelector("#typingText .ch.current");
    if (curEl) {
      curEl.classList.remove("error-flash");
      void curEl.offsetWidth;
      curEl.classList.add("error-flash");
    }
    updateLiveMetrics();

    // Immediate Game Over if errors exceed allowed error budget in Exam mode
    if (a.isExam && a.errors > a.exam.max_errors) {
      finishCurrentExercise(false, "hearts");
    }
  }
}

async function finishCurrentExercise(completedText = true, failKind = null) {
  const a = state.arena;
  if (a.finished) return;
  a.finished = true;
  stopArenaTimer();
  clearKeyboardHighlights();

  const durationSec = Math.max(0.5, (Date.now() - (a.startedAt || Date.now())) / 1000);
  const charsTyped = Math.max(1, a.cursor);
  const wpm = Math.round(((charsTyped / 5) / (durationSec / 60)) * 10) / 10;
  const accuracy = a.totalKeystrokes > 0
    ? Math.max(0, Math.round(((a.totalKeystrokes - a.errors) / a.totalKeystrokes) * 1000) / 10)
    : 100;

  if (!a.isExam) {
    a.completedExercises.add(a.exerciseIndex);
  }
  a.exerciseResults.push({ wpm, accuracy, errors: a.errors, chars: charsTyped, durationSec });

  const isLastPractice = !a.isExam && a.exerciseIndex >= a.exercises.length - 1;
  const submitMode = a.isExam ? "exam" : a.mode;

  let starsEarned = 0;
  let examPassed = null;
  let failReasons = [];
  let leaderboardEntries = null;
  let currentSessionId = null;

  if (state.activeProfileId) {
    try {
      const res = await api(`/api/profiles/${state.activeProfileId}/attempts`, {
        method: "POST",
        body: JSON.stringify({
          lesson_id: a.lessonId,
          lesson_title: a.isExam ? `${a.lessonTitle} — Rhythm Exam` : a.lessonTitle,
          mode: submitMode,
          exercise_index: a.exerciseIndex,
          is_lesson_complete: a.isExam && completedText,
          completed_text: completedText,
          wpm,
          accuracy,
          errors: a.errors,
          total_chars: charsTyped,
          duration_sec: durationSec,
          key_stats: a.keyStats,
        }),
      });
      currentSessionId = res.session_id || null;
      starsEarned = res.stars_earned || 0;
      examPassed = res.exam_passed;
      failReasons = res.fail_reasons || [];
      leaderboardEntries = res.leaderboard || null;
      state.dashboard = res.dashboard;
      if (a.isExam && examPassed) {
        a.examPassedPreviously = true;
      }
    } catch (err) {
      console.error("Failed to save attempt:", err);
    }
  }

  renderExerciseStepper();

  // Populate completion card
  document.getElementById("typingCard").classList.add("hidden");
  const card = document.getElementById("completionCard");
  card.classList.remove("hidden", "exam-failed", "exam-passed");

  const starsEl = document.getElementById("completionStars");
  const failEl = document.getElementById("compFailReasons");
  const nextBtn = document.getElementById("compNextBtn");
  const retryBtn = document.getElementById("compRetryBtn");
  failEl.classList.add("hidden");
  failEl.innerHTML = "";

  document.getElementById("compWpm").textContent = `${wpm} WPM`;
  document.getElementById("compAccuracy").textContent = `${accuracy}%`;
  document.getElementById("compErrors").textContent = a.isExam
    ? `${a.errors} / ${a.exam.max_errors}`
    : String(a.errors);
  document.getElementById("compTimeLabel").textContent = a.isExam ? "Best Streak" : "Time";
  document.getElementById("compTime").textContent = a.isExam
    ? `🔥 ${a.maxStreak}`
    : `${Math.round(durationSec)}s`;

  // Weak keys in this run
  const missedList = Object.entries(a.keyStats)
    .filter(([ch, st]) => st.misses > 0 && ch.trim())
    .sort((x, y) => y[1].misses - x[1].misses)
    .slice(0, 5);
  const weakEl = document.getElementById("compWeakKeys");
  if (missedList.length > 0) {
    weakEl.innerHTML = "Keys to watch: " + missedList
      .map(([ch, st]) => `<span class="key-badge">${escapeHtml(ch)} (${st.misses})</span>`)
      .join(" ");
    weakEl.classList.remove("hidden");
  } else {
    weakEl.classList.add("hidden");
  }

  const lbWrap = document.getElementById("examLeaderboard");
  const nextTierEl = document.getElementById("compNextTier");
  if (a.isExam) {
    renderExamLeaderboard(leaderboardEntries || [], a.lessonTitle, currentSessionId);
    lbWrap.classList.remove("hidden");
    renderNextTierCallout({
      exam: a.exam,
      examPassed: Boolean(examPassed),
      starsEarned,
      wpm,
      accuracy,
      errors: a.errors,
      completedText,
    });
    nextTierEl.classList.remove("hidden");
  } else {
    lbWrap.classList.add("hidden");
    nextTierEl.classList.add("hidden");
  }

  if (a.isExam) {
    if (examPassed) {
      playVictoryFanfare();
      card.classList.add("exam-passed");
      const s = starsEarned || 1;
      starsEl.innerHTML = [1, 2, 3]
        .map((n) => (n <= s ? "★" : '<span style="color:#364766">★</span>'))
        .join("");
      starsEl.classList.remove("hidden");

      const rankLabel = s === 3 ? "Mastery!" : s === 2 ? "Proficient!" : "Graduated!";
      document.getElementById("completionHeading").textContent = `🏆 Lesson Graduated — ${rankLabel}`;
      document.getElementById("completionSub").textContent =
        s === 3
          ? `Flawless rhythm mastery on ${a.lessonTitle}!`
          : `You graduated ${a.lessonTitle}! See what it takes to level up below.`;

      const curIdx = state.curriculum.lessons.findIndex((l) => l.id === a.lessonId);
      const nextLesson = state.curriculum.lessons[curIdx + 1];
      retryBtn.textContent = s === 1 ? "Retry for ★★" : s === 2 ? "Retry for ★★★" : "Replay Exam";
      if (nextLesson) {
        nextBtn.textContent = `Next Lesson: ${nextLesson.title} →`;
        nextBtn.onclick = () => startLesson(nextLesson.id, 0);
      } else {
        nextBtn.textContent = "Back to Curriculum";
        nextBtn.onclick = () => switchView("lessons");
      }
      retryBtn.onclick = () => loadCurrentExercise();
    } else {
      playFailSound();
      card.classList.add("exam-failed");
      starsEl.classList.add("hidden");

      let heading = "Exam Failed — Almost There!";
      if (failKind === "hearts") heading = "💔 Out of Lives — Too Many Errors!";
      else if (failKind === "beat") heading = "⚡ The Beat Outran You!";

      document.getElementById("completionHeading").textContent = heading;
      document.getElementById("completionSub").textContent =
        `Keep pace above ${a.exam.min_wpm} WPM with at most ${a.exam.max_errors} mistakes to graduate this lesson.`;

      const reasons = failReasons.length
        ? failReasons
        : [
            failKind === "hearts"
              ? `Exceeded error limit (${a.errors} mistakes, max ${a.exam.max_errors} allowed)`
              : `Beat Ghost crossed the finish line (${wpm} WPM vs ${a.exam.min_wpm} WPM required)`,
          ];
      failEl.innerHTML = reasons.map((r) => `<div class="comp-fail-item">✕ ${escapeHtml(r)}</div>`).join("");
      failEl.classList.remove("hidden");

      retryBtn.textContent = "Back to Practice Drills";
      retryBtn.onclick = () => {
        a.exerciseIndex = 0;
        loadCurrentExercise();
      };
      nextBtn.textContent = "↻ Retry Rhythm Exam";
      nextBtn.onclick = () => loadCurrentExercise();
    }
    return;
  }

  // Standard Practice Exercise / Custom / Weak Keys completion
  playCompleteSound();
  starsEl.classList.add("hidden");
  retryBtn.textContent = "Retry";
  retryBtn.onclick = () => loadCurrentExercise();

  if (a.mode === "lesson" && isLastPractice && a.exam) {
    document.getElementById("completionHeading").textContent = "Practice Complete! Ready for the Exam?";
    document.getElementById("completionSub").textContent =
      `Beat the ${a.exam.min_wpm} WPM Rhythm Ghost with ≤ ${a.exam.max_errors} mistakes to graduate Lesson ${state.lessonMap[a.lessonId]?.number || ""} and earn stars!`;
    nextBtn.textContent = "⚡ Launch Rhythm Exam →";
    nextBtn.onclick = () => {
      a.exerciseIndex = a.exercises.length;
      loadCurrentExercise();
    };
  } else if (!isLastPractice) {
    document.getElementById("completionHeading").textContent = `Exercise ${a.exerciseIndex + 1} Complete!`;
    document.getElementById("completionSub").textContent =
      `Up next: Exercise ${a.exerciseIndex + 2} of ${a.exercises.length}`;
    nextBtn.textContent = "Next Exercise →";
    nextBtn.onclick = () => {
      a.exerciseIndex += 1;
      loadCurrentExercise();
    };
  } else {
    document.getElementById("completionHeading").textContent = "Practice Session Complete!";
    document.getElementById("completionSub").textContent = "Stats saved automatically to your profile.";
    nextBtn.textContent = "Back to Practice";
    nextBtn.onclick = () => switchView("practice");
  }
}

function renderNextTierCallout({ exam, examPassed, starsEarned, wpm, accuracy, errors, completedText }) {
  const el = document.getElementById("compNextTier");
  el.classList.remove("is-maxed");

  const tiers = getExamTiers(exam);
  if (examPassed && starsEarned >= 3) {
    el.classList.add("is-maxed");
    el.innerHTML = `
      <div class="next-tier-header">👑 Maximum Mastery Achieved (★★★)</div>
      <div class="next-tier-sub">You cleared every speed, accuracy, and error gate on this exam. Ready for the next lesson — or replay to climb the leaderboard!</div>
    `;
    return;
  }

  const nextTier = !examPassed ? tiers[0] : tiers[Math.min(2, starsEarned)];
  const reqs = [];

  // Speed requirement
  const wpmMet = completedText && wpm >= nextTier.minWpm;
  const wpmGap = Math.max(0.1, Math.round((nextTier.minWpm - wpm) * 10) / 10);
  reqs.push({
    label: "Speed",
    met: wpmMet,
    detail: `${wpm} / ${nextTier.minWpm} WPM`,
    delta: !completedText ? "Finish ahead of beat" : wpmMet ? "Met" : `+${wpmGap} WPM needed`,
  });

  // Error limit requirement
  const errMet = errors <= nextTier.maxErr;
  const errOver = errors - nextTier.maxErr;
  reqs.push({
    label: "Errors",
    met: errMet,
    detail: `${errors} / ≤ ${nextTier.maxErr}`,
    delta: errMet ? "Met" : `${errOver} fewer ${errOver === 1 ? "error" : "errors"}`,
  });

  // Accuracy requirement (for 2★ & 3★)
  if (nextTier.minAcc > 0) {
    const accMet = accuracy >= nextTier.minAcc;
    const accGap = Math.max(0.1, Math.round((nextTier.minAcc - accuracy) * 10) / 10);
    reqs.push({
      label: "Accuracy",
      met: accMet,
      detail: `${accuracy}% / ≥ ${nextTier.minAcc}%`,
      delta: accMet ? "Met" : `+${accGap}% needed`,
    });
  }

  const headerTitle = !examPassed
    ? `🎯 What It Takes to Pass (${nextTier.starsText} ${nextTier.name})`
    : `🎯 Next Level — ${nextTier.starsText} ${nextTier.name}`;

  el.innerHTML = `
    <div class="next-tier-header">
      <span>${headerTitle}</span>
      <span class="next-tier-sub">${reqs.filter((r) => r.met).length}/${reqs.length} gates met</span>
    </div>
    <div class="next-tier-reqs">
      ${reqs
        .map(
          (r) => `
            <div class="tier-req ${r.met ? "met" : "gap"}">
              <div class="tier-req-top">
                <span>${r.label}</span>
                <span class="tier-req-status">${r.met ? "✓" : "▲"}</span>
              </div>
              <div class="tier-req-detail">${r.detail}</div>
              <div class="tier-req-detail tier-req-delta">${r.delta}</div>
            </div>
          `
        )
        .join("")}
    </div>
  `;
}

function formatShortDate(isoStr) {
  if (!isoStr) return "";
  const dt = new Date(isoStr);
  if (isNaN(dt.getTime())) return isoStr;
  return dt.toLocaleString(undefined, {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

function buildLeaderboardRowsHtml(entries, highlightSessionId = null) {
  if (!entries || entries.length === 0) {
    return `<div class="lb-empty">No passing exam runs recorded for this lesson yet — pass the exam to claim #1!</div>`;
  }
  const medals = { 1: "🥇", 2: "🥈", 3: "🥉" };
  return entries
    .map((entry) => {
      const isMe = entry.profile_id === state.activeProfileId;
      const isNew = highlightSessionId !== null && entry.session_id === highlightSessionId;
      const rankLabel = medals[entry.rank] || `#${entry.rank}`;
      const starsHtml = [1, 2, 3]
        .map((n) => (n <= entry.stars ? "★" : '<span class="star-empty">★</span>'))
        .join("");
      const errLabel = entry.errors === 1 ? "1 err" : `${entry.errors} err`;
      const dateStr = formatShortDate(entry.completed_at);
      return `
        <div class="lb-row${isMe ? " is-me" : ""}${isNew ? " is-current-run" : ""}">
          <span class="lb-rank">${rankLabel}</span>
          <span class="lb-name">
            ${escapeHtml(entry.profile_name)}
            ${isMe ? '<span class="lb-you-pill">YOU</span>' : ""}
            ${isNew ? '<span class="lb-new-pill">NEW</span>' : ""}
          </span>
          <span class="lb-stars" aria-label="${entry.stars} stars">${starsHtml}</span>
          <span class="lb-wpm">${entry.wpm} WPM</span>
          <span class="lb-meta">${entry.accuracy}% · ${errLabel}</span>
          <span class="lb-date" title="${escapeHtml(entry.completed_at)}">${escapeHtml(dateStr)}</span>
        </div>
      `;
    })
    .join("");
}

function renderExamLeaderboard(entries, lessonTitle, highlightSessionId = null) {
  const titleEl = document.getElementById("lbTitle");
  const badgeEl = document.getElementById("lbRankBadge");
  const listEl = document.getElementById("lbList");

  titleEl.textContent = `🏆 Top 10 Runs · ${lessonTitle}`;
  badgeEl.classList.remove("is-first");

  if (!entries || entries.length === 0) {
    badgeEl.textContent = "Top 10";
    listEl.innerHTML = buildLeaderboardRowsHtml([], null);
    return;
  }

  const newEntry = highlightSessionId
    ? entries.find((e) => e.session_id === highlightSessionId)
    : null;
  const bestMine = entries.find((e) => e.profile_id === state.activeProfileId);

  if (newEntry && newEntry.rank === 1) {
    badgeEl.textContent = "👑 New #1 Record!";
    badgeEl.classList.add("is-first");
  } else if (newEntry) {
    badgeEl.textContent = `This Run: #${newEntry.rank} of ${entries.length}`;
  } else if (bestMine) {
    badgeEl.textContent = `Your Best: #${bestMine.rank}`;
    if (bestMine.rank === 1) badgeEl.classList.add("is-first");
  } else {
    badgeEl.textContent = `Top ${entries.length}`;
  }

  listEl.innerHTML = buildLeaderboardRowsHtml(entries, highlightSessionId);
}

async function openLessonLeaderboardModal(lessonId) {
  const lesson = state.lessonMap[lessonId];
  if (!lesson) return;

  const modal = document.getElementById("leaderboardModal");
  const titleEl = document.getElementById("lbModalTitle");
  const subEl = document.getElementById("lbModalSub");
  const listEl = document.getElementById("lbModalList");
  const takeBtn = document.getElementById("lbModalTakeExamBtn");

  titleEl.textContent = `🏆 Top 10 · Lesson ${lesson.number}: ${lesson.title}`;
  subEl.textContent =
    `Pass Gate: ≥ ${lesson.exam.min_wpm} WPM · ≤ ${lesson.exam.max_errors} errors · ★★★ Mastery: ≥ ${lesson.exam.star3_wpm} WPM · ≤ 1 error`;
  listEl.innerHTML = `<div class="lb-empty">Loading leaderboard...</div>`;
  takeBtn.onclick = () => {
    modal.classList.add("hidden");
    startLesson(lesson.id, lesson.exercises.length);
  };

  modal.classList.remove("hidden");

  try {
    const data = await api(`/api/lessons/${lesson.id}/leaderboard`);
    listEl.innerHTML = buildLeaderboardRowsHtml(data.entries || [], null);
  } catch (err) {
    listEl.innerHTML = `<div class="lb-empty">Could not load leaderboard: ${escapeHtml(err.message)}</div>`;
  }
}

// --- Visual Keyboard ---
function buildVisualKeyboard() {
  const kb = document.getElementById("visualKeyboard");
  kb.innerHTML = "";
  for (const row of KB_ROWS) {
    const rowEl = document.createElement("div");
    rowEl.className = "kb-row";
    for (const k of row) {
      const keyEl = document.createElement("div");
      keyEl.className = "kb-key"
        + (k.width ? ` ${k.width}` : "")
        + (k.modifier ? " is-modifier" : "")
        + (k.finger ? ` f-${k.finger}` : "")
        + (k.home ? " is-home" : "");
      keyEl.dataset.code = k.code;

      if (k.modifier || k.code === "Space") {
        keyEl.innerHTML = `<span class="kb-main" style="font-size:12px">${escapeHtml(k.label)}</span>`;
      } else {
        const displayRu = /^[а-яё]$/.test(k.ru) ? k.ru.toUpperCase() : k.ru;
        const showShift = k.shift && k.shift !== displayRu;
        keyEl.innerHTML = `
          ${showShift ? `<span class="kb-shift">${escapeHtml(k.shift)}</span>` : ""}
          <span class="kb-main">${escapeHtml(displayRu)}</span>
          ${k.latin ? `<span class="kb-latin">${escapeHtml(k.latin)}</span>` : ""}
        `;
      }
      rowEl.appendChild(keyEl);
    }
    kb.appendChild(rowEl);
  }
}

function clearKeyboardHighlights() {
  document.querySelectorAll(".kb-key.is-target, .kb-key.is-shift-target").forEach((el) => {
    el.classList.remove("is-target", "is-shift-target");
  });
}

function highlightNextKey() {
  clearKeyboardHighlights();
  const a = state.arena;
  const expected = a.text[a.cursor];
  const cueText = document.getElementById("fingerCueText");
  const cueDot = document.getElementById("fingerCueDot");

  if (!expected) {
    cueText.textContent = "Complete!";
    return;
  }

  const info = CHAR_TO_KEY[expected];
  if (!info) {
    cueText.textContent = `Type "${expected}"`;
    return;
  }

  const keyEl = document.querySelector(`.kb-key[data-code="${info.code}"]`);
  if (keyEl) keyEl.classList.add("is-target");

  const fMeta = FINGER_NAMES[info.finger] || { label: "Finger", color: "#38bdf8", hand: "left" };
  cueDot.style.background = fMeta.color;

  let shiftText = "";
  if (info.needsShift) {
    const shiftCode = fMeta.hand === "left" ? "ShiftRight" : "ShiftLeft";
    const shiftEl = document.querySelector(`.kb-key[data-code="${shiftCode}"]`);
    if (shiftEl) shiftEl.classList.add("is-shift-target");
    shiftText = fMeta.hand === "left" ? "Right Shift + " : "Left Shift + ";
  }

  const displayChar = expected === " " ? "Space" : expected;
  cueText.textContent = `${shiftText}${fMeta.label} → "${displayChar}"`;
}

function flashKeyFeedback(code, isHit) {
  const keyEl = document.querySelector(`.kb-key[data-code="${code}"]`);
  if (!keyEl) return;
  const cls = isHit ? "is-hit" : "is-miss";
  keyEl.classList.remove("is-hit", "is-miss");
  void keyEl.offsetWidth;
  keyEl.classList.add(cls);
  setTimeout(() => keyEl.classList.remove(cls), 180);
}

// --- Practice View ---
async function refreshPracticeWeakKeys() {
  if (!state.activeProfileId) return;
  const chipsEl = document.getElementById("practiceWeakChips");
  const keyStats = state.dashboard?.key_stats || [];
  const weak = keyStats
    .filter((k) => k.misses > 0 && /^[а-яё]$/.test(k.char))
    .sort((a, b) => a.accuracy - b.accuracy || b.misses - a.misses)
    .slice(0, 6);

  if (weak.length === 0) {
    chipsEl.innerHTML = `<span class="muted">No trouble keys recorded yet — starting a drill will practice common tricky keys (Ф, Ж, Э, Х, Ъ, Ё).</span>`;
  } else {
    chipsEl.innerHTML = weak
      .map(
        (k) => `
          <span class="weak-chip">
            ${escapeHtml(k.char.toUpperCase())}
            <span class="weak-chip-acc">${k.accuracy}%</span>
          </span>
        `
      )
      .join("");
  }
}

async function launchWeakKeysDrill() {
  if (!state.activeProfileId) return;
  const drill = await api(`/api/profiles/${state.activeProfileId}/weak-keys-drill`);
  startCustomOrDrill({
    mode: "weak-keys",
    id: drill.id,
    title: drill.title,
    meta: drill.personalized ? "Personalized Weak Keys Drill" : "Tricky Keys Drill",
    tip: `Focus keys: ${drill.focus_keys.map((k) => k.toUpperCase()).join(", ")}`,
    exercises: drill.exercises,
  });
}

function launchCustomText() {
  const raw = document.getElementById("customTextInput").value.trim().replace(/\s+/g, " ");
  if (raw.length < 5) {
    alert("Please enter at least 5 characters of Russian text to practice.");
    return;
  }
  startCustomOrDrill({
    mode: "custom",
    id: "custom-practice",
    title: "Custom Russian Practice",
    meta: "Free Typing Mode",
    tip: "Focus on smooth rhythm and accuracy.",
    exercises: [{ title: "Your Custom Text", text: raw }],
  });
}

// --- Stats View ---
function renderStatsView() {
  if (!state.dashboard) return;
  const { summary, key_stats, sessions } = state.dashboard;

  const cardsEl = document.getElementById("statsSummaryCards");
  const tiles = [
    { label: "Lessons Done", val: `${summary.completed_lessons}/${summary.total_lessons}` },
    { label: "Stars Earned", val: `${summary.total_stars}/${summary.max_stars} ★` },
    { label: "Best WPM", val: `${summary.best_wpm}` },
    { label: "Avg WPM", val: `${summary.avg_wpm}` },
    { label: "Avg Accuracy", val: `${summary.avg_accuracy}%` },
    { label: "Chars Typed", val: `${summary.total_chars.toLocaleString()}` },
  ];
  cardsEl.innerHTML = tiles
    .map(
      (t) => `
        <div class="stat-tile">
          <div class="stat-tile-label">${t.label}</div>
          <div class="stat-tile-val">${t.val}</div>
        </div>
      `
    )
    .join("");

  // Heatmap in ЙЦУКЕН order
  const statMap = Object.fromEntries(key_stats.map((k) => [k.char, k]));
  const hmRows = [
    ["ё", "й", "ц", "у", "к", "е", "н", "г", "ш", "щ", "з", "х", "ъ"],
    ["ф", "ы", "в", "а", "п", "р", "о", "л", "д", "ж", "э"],
    ["я", "ч", "с", "м", "и", "т", "ь", "б", "ю"],
  ];

  const hmEl = document.getElementById("keyHeatmap");
  hmEl.innerHTML = hmRows
    .map(
      (row) => `
        <div class="hm-row">
          ${row
            .map((ch) => {
              const s = statMap[ch];
              let cls = "hm-none";
              let accTxt = "—";
              let title = `${ch.toUpperCase()}: untested`;
              if (s && s.hits + s.misses > 0) {
                accTxt = `${Math.round(s.accuracy)}%`;
                title = `${ch.toUpperCase()}: ${s.accuracy}% (${s.hits} hits, ${s.misses} misses)`;
                cls = s.accuracy >= 95 ? "hm-high" : s.accuracy >= 85 ? "hm-mid" : "hm-low";
              }
              return `
                <div class="hm-key ${cls}" title="${title}">
                  <span class="hm-char">${ch}</span>
                  <span class="hm-acc">${accTxt}</span>
                </div>
              `;
            })
            .join("")}
        </div>
      `
    )
    .join("");

  // Recent sessions table
  const tbody = document.getElementById("sessionsTableBody");
  if (!sessions.length) {
    tbody.innerHTML = `<tr><td colspan="6" class="empty-cell">Complete an exercise to see your history.</td></tr>`;
    return;
  }

  tbody.innerHTML = sessions
    .map((s) => {
      const dt = new Date(s.completed_at);
      const when = isNaN(dt.getTime()) ? s.completed_at : dt.toLocaleString();
      return `
        <tr>
          <td><strong>${escapeHtml(s.lesson_title)}</strong></td>
          <td>${s.wpm} WPM</td>
          <td>${s.accuracy}%</td>
          <td>${s.errors}</td>
          <td>${Math.round(s.duration_sec)}s</td>
          <td style="color: var(--text-muted)">${escapeHtml(when)}</td>
        </tr>
      `;
    })
    .join("");
}

// --- Toggles & Events ---
function syncToggleButtons() {
  const latinBtn = document.getElementById("toggleLatinBtn");
  const soundBtn = document.getElementById("toggleSoundBtn");
  const kbWrap = document.getElementById("keyboardWrap");

  latinBtn.classList.toggle("active", state.showLatin);
  soundBtn.classList.toggle("active", state.soundEnabled);
  kbWrap.classList.toggle("hide-latin", !state.showLatin);
}

function bindEvents() {
  // Navigation
  document.querySelectorAll(".nav-tab").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });
  document.getElementById("brandHome").addEventListener("click", () => switchView("lessons"));
  document.getElementById("backToLessonsBtn").addEventListener("click", () => switchView("lessons"));
  document.getElementById("restartExerciseBtn").addEventListener("click", () => loadCurrentExercise());
  document.getElementById("arenaLeaderboardBtn").addEventListener("click", () => {
    if (state.arena.lessonId) openLessonLeaderboardModal(state.arena.lessonId);
  });

  const lbModal = document.getElementById("leaderboardModal");
  document.getElementById("closeLbModalBtn").addEventListener("click", () => lbModal.classList.add("hidden"));
  document.getElementById("lbModalCloseBtn").addEventListener("click", () => lbModal.classList.add("hidden"));
  lbModal.addEventListener("click", (e) => {
    if (e.target === lbModal) lbModal.classList.add("hidden");
  });

  // Toggles
  document.getElementById("toggleLatinBtn").addEventListener("click", () => {
    state.showLatin = !state.showLatin;
    localStorage.setItem("klaviatura_latin", String(state.showLatin));
    syncToggleButtons();
  });

  document.getElementById("toggleSoundBtn").addEventListener("click", () => {
    state.soundEnabled = !state.soundEnabled;
    localStorage.setItem("klaviatura_sound", String(state.soundEnabled));
    syncToggleButtons();
  });

  document.getElementById("toggleBeatBtn").addEventListener("click", () => {
    state.beatEnabled = !state.beatEnabled;
    localStorage.setItem("klaviatura_beat", String(state.beatEnabled));
    document.getElementById("toggleBeatBtn").textContent = state.beatEnabled
      ? "🎵 Beat: ON"
      : "🔇 Beat: OFF";
    document.getElementById("typingCard").focus();
  });

  // Dismiss layout warning
  document.getElementById("dismissLayoutAlertBtn").addEventListener("click", () => {
    state.layoutAlertVisible = false;
    document.getElementById("layoutAlert").classList.add("hidden");
    document.getElementById("typingCard").focus();
  });

  // Profile dropdown
  const profileBtn = document.getElementById("profileBtn");
  const dropdown = document.getElementById("profileDropdown");
  profileBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    dropdown.classList.toggle("hidden");
  });
  document.addEventListener("click", () => dropdown.classList.add("hidden"));

  document.getElementById("openNewProfileBtn").addEventListener("click", (e) => {
    e.stopPropagation();
    dropdown.classList.add("hidden");
    openProfileModal(false);
  });

  document.getElementById("cancelProfileModalBtn").addEventListener("click", () => {
    document.getElementById("profileModal").classList.add("hidden");
  });

  document.getElementById("profileForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const input = document.getElementById("profileNameInput");
    const errEl = document.getElementById("profileFormError");
    const name = input.value.trim();
    if (!name) return;

    try {
      const res = await api("/api/profiles", {
        method: "POST",
        body: JSON.stringify({ name }),
      });
      await reloadProfiles();
      await selectProfile(res.profile.id);
      document.getElementById("profileModal").classList.add("hidden");
      switchView("lessons");
    } catch (err) {
      errEl.textContent = err.message;
      errEl.classList.remove("hidden");
    }
  });

  // Practice actions
  document.getElementById("startWeakDrillBtn").addEventListener("click", launchWeakKeysDrill);
  document.getElementById("startCustomBtn").addEventListener("click", launchCustomText);
  document.querySelectorAll("[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.getElementById("customTextInput").value = CUSTOM_PRESETS[btn.dataset.preset] || "";
    });
  });

  // Global keyboard listener for typing arena
  window.addEventListener("keydown", handleArenaKeydown);
}

function escapeHtml(str) {
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

init().catch((err) => console.error("Init error:", err));
