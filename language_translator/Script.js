// ===============================
// 80+ Languages
// ===============================

const languages = {
    auto: "Detect Language",
    en: "English",
    hi: "Hindi",
    mr: "Marathi",
    bn: "Bengali",
    ta: "Tamil",
    te: "Telugu",
    gu: "Gujarati",
    kn: "Kannada",
    ml: "Malayalam",
    pa: "Punjabi",
    ur: "Urdu",
    ne: "Nepali",
    ar: "Arabic",
    zh: "Chinese",
    ja: "Japanese",
    ko: "Korean",
    th: "Thai",
    vi: "Vietnamese",
    id: "Indonesian",
    ms: "Malay",
    tr: "Turkish",
    fa: "Persian",
    ru: "Russian",
    uk: "Ukrainian",
    pl: "Polish",
    cs: "Czech",
    sk: "Slovak",
    hu: "Hungarian",
    ro: "Romanian",
    bg: "Bulgarian",
    sr: "Serbian",
    hr: "Croatian",
    sl: "Slovenian",
    el: "Greek",
    it: "Italian",
    fr: "French",
    es: "Spanish",
    pt: "Portuguese",
    de: "German",
    nl: "Dutch",
    sv: "Swedish",
    no: "Norwegian",
    da: "Danish",
    fi: "Finnish",
    is: "Icelandic",
    et: "Estonian",
    lv: "Latvian",
    lt: "Lithuanian",
    sq: "Albanian",
    mt: "Maltese",
    he: "Hebrew",
    sw: "Swahili",
    am: "Amharic",
    zu: "Zulu",
    af: "Afrikaans",
    so: "Somali",
    yo: "Yoruba",
    ig: "Igbo",
    ha: "Hausa",
    ca: "Catalan",
    eu: "Basque",
    gl: "Galician",
    cy: "Welsh",
    ga: "Irish",
    lb: "Luxembourgish",
    mk: "Macedonian",
    kk: "Kazakh",
    uz: "Uzbek",
    ky: "Kyrgyz",
    mn: "Mongolian",
    hy: "Armenian",
    ka: "Georgian",
    az: "Azerbaijani",
    be: "Belarusian",
    la: "Latin",
    km: "Khmer",
    lo: "Lao",
    my: "Myanmar",
    ps: "Pashto",
    tg: "Tajik",
    tk: "Turkmen",
    si: "Sinhala",
    or: "Odia",
    as: "Assamese",
    tl: "Filipino"
};

// ===============================
// Elements
// ===============================

const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");
const count = document.getElementById("count");

const sourceLang = document.getElementById("sourceLang");
const targetLang = document.getElementById("targetLang");

// ===============================
// Populate Languages
// ===============================

for (let code in languages) {

    let option1 = document.createElement("option");
    option1.value = code;
    option1.textContent = languages[code];
    sourceLang.appendChild(option1);

    if (code !== "auto") {

        let option2 = document.createElement("option");
        option2.value = code;
        option2.textContent = languages[code];
        targetLang.appendChild(option2);
    }
}

sourceLang.value = "auto";
targetLang.value = "hi";

// ===============================
// Character Counter
// ===============================

inputText.addEventListener("input", () => {

    count.innerText =
        `${inputText.value.length} / 2000`;

});

// ===============================
// Translate Button
// ===============================

document
    .getElementById("translateBtn")
    .addEventListener("click", translateText);

// ===============================
// Translate Function
// ===============================

async function translateText() {

    const text = inputText.value.trim();

    if (!text) {
        alert("Please enter text");
        return;
    }

    outputText.value = "🤖 AI is translating...";

    const source = sourceLang.value === "auto" ? "en" : sourceLang.value;
    const target = targetLang.value;

    try {

        const response = await fetch(
            `https://api.mymemory.translated.net/get?q=${encodeURIComponent(text)}&langpair=${source}|${target}`
        );

        const data = await response.json();

        outputText.value =
            data.responseData.translatedText;

    } catch (error) {

        console.error(error);

        outputText.value =
            "❌ Translation service unavailable.";
    }
}

// ===============================
// Copy Translation
// ===============================

function copyText() {

    if (!outputText.value) return;

    navigator.clipboard
        .writeText(outputText.value);

    alert("✅ Copied Successfully");
}

// ===============================
// Clear Input
// ===============================

function clearInput() {

    inputText.value = "";

    count.innerText =
        "0 / 2000";
}

// ===============================
// Clear All
// ===============================

document
    .getElementById("clearBtn")
    .addEventListener("click", () => {

        inputText.value = "";
        outputText.value = "";

        count.innerText =
            "0 / 2000";

    });

// ===============================
// Text To Speech
// ===============================

function speakText(id) {

    const text =
        document.getElementById(id).value;

    if (!text) return;

    const speech =
        new SpeechSynthesisUtterance(text);

    speech.lang =
        targetLang.value;

    window.speechSynthesis.speak(speech);
}

// ===============================
// Swap Languages
// ===============================

document
    .getElementById("swapBtn")
    .addEventListener("click", () => {

        let temp =
            sourceLang.value;

        sourceLang.value =
            targetLang.value;

        targetLang.value =
            temp;

        let tempText =
            inputText.value;

        inputText.value =
            outputText.value;

        outputText.value =
            tempText;

    });

// ===============================
// Ctrl + Enter Shortcut
// ===============================

inputText.addEventListener(
    "keydown",
    (e) => {

        if (
            e.ctrlKey &&
            e.key === "Enter"
        ) {

            translateText();
        }
    }
);