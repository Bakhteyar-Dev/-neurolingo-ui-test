import os
import uuid
import base64
import gradio as gr
from datetime import datetime

WHISPER_SIZE = "small"
MBART_MODEL_ID = "Bakhteyar/mbart-en-to-bal-19k"
TTS_MODEL_ID = "facebook/mms-tts-bcc-script_arabic"

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

LOGO_PATH = "assets/neurolingo_logo.png"


def make_output_audio_path():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    unique_id = uuid.uuid4().hex[:6]
    return os.path.join(OUTPUT_DIR, f"balochi_speech_{timestamp}_{unique_id}.wav")


def image_to_base64(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def english_speech_to_text(audio_path):
    if audio_path is None:
        return ""
    return "Sample English speech text for UI testing."


def english_to_balochi(english_text):
    if not english_text or not english_text.strip():
        return ""
    return "ایشی نمونہ بلوچی ترجمانی متن انت"


def balochi_text_to_speech(balochi_text):
    return None


def translate_speech(audio_file):
    try:
        if audio_file is None:
            return None

        english_text = english_speech_to_text(audio_file)
        if not english_text:
            return None

        balochi_text = english_to_balochi(english_text)
        if not balochi_text:
            return None

        output_audio = balochi_text_to_speech(balochi_text)
        return output_audio

    except Exception:
        return None


custom_css = """
:root {
    --page-bg: #f4f9ff;
    --card-bg: rgba(255, 255, 255, 0.92);
    --panel-bg: #ffffff;
    --panel-soft: #f7fbff;
    --border: #cfe7fb;
    --border-strong: #a8d8f5;
    --blue: #0ea5e9;
    --blue2: #2563eb;
    --purple: #7c3aed;
    --text: #0f172a;
    --muted: #475569;
}

html,
body,
#root,
.gradio-container,
main {
    margin: 0 !important;
    padding: 0 !important;
    width: 100% !important;
    min-width: 100% !important;
    min-height: 100vh !important;
    overflow-x: hidden;
    background:
        radial-gradient(circle at 12% 10%, rgba(56,189,248,0.14), transparent 30%),
        radial-gradient(circle at 88% 85%, rgba(37,99,235,0.12), transparent 34%),
        linear-gradient(135deg, #ffffff 0%, #f7fbff 45%, #eaf6ff 100%) !important;
}

.gradio-container {
    color: var(--text) !important;
    font-family: 'Segoe UI', sans-serif !important;
    max-width: none !important;
    width: 100% !important;
    margin: 0 !important;
    padding: 18px 22px 12px 22px !important;
    box-sizing: border-box !important;
    min-height: 100vh !important;
}

/* TOP HEADER */
#hero {
    position: relative;
    width: min(1120px, calc(100vw - 44px));
    margin: 0 auto 24px auto;
    box-sizing: border-box;
    display: flex;
    justify-content: flex-start;
    align-items: center;
    padding: 28px 32px;
    border-radius: 22px;
    border: 1px solid var(--border);
    background: var(--card-bg);
    box-shadow: 0 14px 34px rgba(15, 23, 42, 0.08);
    backdrop-filter: blur(12px);
}

#hero-right {
    position: absolute;
    top: 22px;
    right: 32px;
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 16px;
}

#language-toggle-box {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 10px;
    background: #ffffff;
    padding: 7px 12px;
    border-radius: 999px;
    border: 1px solid #d6e4f0;
    box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
}

#brand {
    display: flex;
    align-items: center;
    gap: 16px;
}

#logo {
    width: 86px;
    height: 58px;
    object-fit: cover;
    border-radius: 14px;
    background: #f8fbff;
    box-shadow: 0 10px 24px rgba(14, 165, 233, 0.16);
    border: 1px solid #d8edfb;
}

#main-title {
    color: #000000;
    font-size: 34px;
    font-weight: 900;
    margin: 0;
    line-height: 1.05;
    letter-spacing: 0.3px;
}

#subtitle {
    color: #000000;
    font-size: 15px;
    margin-top: 5px;
}

/* TOP BUTTON */
#chip {
    color: #ffffff !important;
    background: #0b5cad !important;
    border: 1px solid #0b5cad !important;
    border-radius: 999px !important;
    padding: 9px 18px !important;
    font-weight: 900 !important;
    font-size: 13px !important;
    box-shadow: 0 8px 18px rgba(11, 92, 173, 0.22) !important;
    white-space: nowrap !important;
}

.toggle-text {
    color: var(--text);
    font-size: 14px;
    font-weight: 800;
    white-space: nowrap;
}

.switch {
    position: relative;
    display: inline-block;
    width: 64px;
    height: 34px;
}

.switch input {
    opacity: 0;
    width: 0;
    height: 0;
    border: none !important;
}

.slider {
    position: absolute;
    cursor: pointer;
    inset: 0;
    background-color: #e2e8f0;
    transition: 0.25s;
    border-radius: 999px;
    border: 1px solid #d6e4f0;
}

.slider:before {
    position: absolute;
    content: "";
    height: 28px;
    width: 28px;
    left: 3px;
    top: 2px;
    background-color: #ffffff;
    transition: 0.25s;
    border-radius: 50%;
    box-shadow: 0 3px 8px rgba(15, 23, 42, 0.16);
}

.switch input:checked + .slider {
    background: linear-gradient(135deg, #38bdf8, #2563eb);
}

.switch input:checked + .slider:before {
    transform: translateX(30px);
}

/* MAIN CARD */
#system-card {
    width: min(1120px, calc(100vw - 44px));
    margin-left: auto !important;
    margin-right: auto !important;
    box-sizing: border-box;
    border-radius: 24px;
    border: 1px solid var(--border);
    background: rgba(255, 255, 255, 0.84) !important;
    box-shadow:
        0 16px 40px rgba(15, 23, 42, 0.08),
        inset 0 0 22px rgba(56,189,248,0.04);
    backdrop-filter: blur(14px);
    padding: 18px;
    overflow: visible !important;
}

#flow {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 10px;
    color: var(--text);
    font-size: 15px;
    font-weight: 800;
    margin-bottom: 12px;
    flex-wrap: wrap;
}

.flow-pill {
    padding: 7px 14px;
    border-radius: 999px;
    color: #075fb8;
    background: linear-gradient(135deg, #ffffff 0%, #eef8ff 55%, #dbeeff 100%);
    border: 1px solid var(--border-strong);
    box-shadow: 0 8px 18px rgba(14, 165, 233, 0.10);
}

#flow > span:not(.flow-pill) {
    color: #334155 !important;
}

/* REMOVE GRADIO DEFAULT BOXES INSIDE MAIN CARD */
#system-card,
#system-card > div,
#system-card .gradio-row,
#system-card .gradio-column,
#system-card .form,
#system-card .block,
#system-card .gr-form,
#system-card .wrap,
#system-card .gr-box {
    background: transparent !important;
    box-shadow: none !important;
}

/* AUDIO PANELS */
#input-audio,
#output-audio {
    min-height: 190px !important;
    max-height: 205px !important;
    position: relative !important;
    overflow: visible !important;
    border: 1px solid #d7e7f7 !important;
    border-radius: 18px !important;
    background: #ffffff !important;
    box-shadow: 0 12px 26px rgba(15, 23, 42, 0.06) !important;
}

#input-audio > div,
#output-audio > div,
#input-audio .audio-container,
#output-audio .audio-container,
#input-audio .wrap,
#output-audio .wrap,
#input-audio .block,
#output-audio .block {
    background: #ffffff !important;
    border-radius: 18px !important;
    color: var(--text) !important;
}

#output-audio .audio-container {
    background: linear-gradient(135deg, #ffffff 0%, #f4fbff 100%) !important;
}

/* LABELS */
label,
.gradio-container label,
label span,
.gradio-container label span {
    color: var(--text) !important;
    font-weight: 900 !important;
}

#input-audio label,
#output-audio label {
    background: linear-gradient(135deg, #ffffff 0%, #eaf6ff 55%, #dbeafe 100%) !important;
    color: #000000 !important;
    border: 1px solid var(--border-strong) !important;
    border-radius: 999px !important;
    padding: 9px 18px !important;
    font-weight: 900 !important;
    box-shadow: 0 8px 18px rgba(14, 165, 233, 0.12) !important;
}

#input-audio label span,
#output-audio label span {
    color: #000000 !important;
    font-weight: 900 !important;
}

/* FORM CONTROLS */
textarea,
input {
    background-color: #ffffff !important;
    color: var(--text) !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 12px !important;
}

.block {
    border-radius: 18px !important;
    background: #ffffff !important;
}

.audio-container {
    background-color: #ffffff !important;
}

/* INPUT AUDIO CONTROLS */
#input-audio button,
#input-audio select,
#input-audio option,
#input-audio span {
    color: var(--text) !important;
}

#input-audio button {
    background: #ffffff !important;
    color: var(--text) !important;
    border: 1px solid #d6e4f0 !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    box-shadow: 0 8px 16px rgba(15, 23, 42, 0.08) !important;
}

#input-audio button span {
    color: var(--text) !important;
}

#input-audio button svg {
    fill: #2563eb !important;
    stroke: #2563eb !important;
}

#input-audio button:hover {
    background: #f0f8ff !important;
    color: var(--text) !important;
    border-color: #93c5fd !important;
    box-shadow: 0 10px 22px rgba(37, 99, 235, 0.16) !important;
}

#input-audio button:hover span {
    color: var(--text) !important;
}

#input-audio select {
    background: #ffffff !important;
    color: var(--text) !important;
    border: 1px solid #d6e4f0 !important;
    border-radius: 8px !important;
}

/* Record button icon/dot */
#input-audio button svg,
#input-audio button path,
#input-audio button circle {
    fill: #2563eb !important;
    stroke: #2563eb !important;
}

/* BOTTOM TRANSLATE AREA */
#bottom-action-row {
    background: transparent !important;
    align-items: center !important;
    justify-content: center !important;
    margin-top: 18px !important;
    padding: 0 !important;
}

#bottom-action-row,
#bottom-action-row > div,
#bottom-action-row .form,
#bottom-action-row .block,
#bottom-action-row .gr-form,
#bottom-action-row .wrap,
#bottom-action-row .gr-box {
    background: transparent !important;
    box-shadow: none !important;
    border: none !important;
}

#translate-column,
#translate-column > div,
#translate-column .form,
#translate-column .block,
#translate-column .gr-form,
#translate-column .wrap,
#translate-column .gr-box {
    background: transparent !important;
    box-shadow: none !important;
    border: none !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* MAIN TRANSLATE BUTTON */
#translate-main-button,
#translate-main-button button,
#translate-main-button > button {
    background: #0b5cad !important;
    background-color: #0b5cad !important;
    border: none !important;
    color: white !important;
    font-weight: 900 !important;
    font-size: 18px !important;
    border-radius: 22px !important;
    height: 52px !important;
    min-height: 52px !important;
    width: 58% !important;
    min-width: 360px !important;
    max-width: 520px !important;
    box-shadow: 0 10px 22px rgba(11, 92, 173, 0.28) !important;
    text-align: center !important;
    padding: 0 18px !important;
    margin: 0 auto !important;
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
}

#translate-main-button:hover,
#translate-main-button button:hover,
#translate-main-button > button:hover {
    background: #084b91 !important;
    filter: none !important;
    box-shadow: 0 12px 26px rgba(11, 92, 173, 0.34) !important;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    margin-top: 10px;
}

/* MOBILE FIX */
@media screen and (max-width: 800px) {
    .gradio-container {
        padding: 10px !important;
    }

    #hero,
    #system-card {
        width: calc(100vw - 20px);
    }

    #hero {
        flex-direction: column;
        align-items: flex-start;
        padding: 16px;
        gap: 16px;
    }

    #hero-right {
        position: static;
        align-items: flex-start;
        width: 100%;
    }

    #language-toggle-box {
        justify-content: flex-start;
    }

    #main-title {
        font-size: 27px;
    }

    #subtitle {
        font-size: 13px;
    }

    #logo {
        width: 72px;
        height: 50px;
    }

    #chip {
        font-size: 12px !important;
        padding: 8px 14px !important;
    }

    #translate-main-button,
    #translate-main-button button,
    #translate-main-button > button {
        font-size: 16px !important;
        height: 48px !important;
        min-height: 48px !important;
        border-radius: 20px !important;
        width: 90% !important;
        min-width: 0 !important;
    }
}
"""


custom_js = """
function setupNeurolingoLanguageToggle() {
    const enToBal = {
        "A Natural Language Translator from English to Balochi": "نیچرل لینگوئج رجانکارے ۔ انگریزی ءَ چہ بلوچی ءَ",
        "Speech-to-Speech Translator": "گپ ءِ سرا گپ ءِ رجانکار",
        "English Speech": "انگریزی تواربند",
        "AI Translation": "اے آئی رجانک",
        "Balochi Speech": "بلوچی تواربند",
        "Translate to Balochi Speech": "بلوچی ءَ رجانک بِکن ئِے",
        "Record": "ریکارڈ",
        "Stop":   " بند کن",
        "Neurolingo": "نیورولِنگو",
        "Resume":    "پدا بندات کن"
    };

    const balToEn = {
        "نیچرل لینگوئج رجانکارے ۔ انگریزی ءَ چہ بلوچی ءَ": "A Natural Language Translator from English to Balochi",
        "گپ ءِ سرا گپ ءِ رجانکار": "Speech-to-Speech Translator",
        "انگریزی تواربند": "English Speech",
        "اے آئی رجانک": "AI Translation",
        "بلوچی تواربند": "Balochi Speech",
        "بلوچی ءَ رجانک بِکن ئِے": "Translate to Balochi Speech",
        "ریکارڈ": "Record",
        "بند کن":   "Stop",
        "نیورولِنگو": "Neurolingo",
        "پدا بندات کن": "Resume"
    };

    function replaceTextInPage(map) {
        const walker = document.createTreeWalker(
            document.body,
            NodeFilter.SHOW_TEXT,
            {
                acceptNode: function(node) {
                    const text = node.nodeValue.trim();
                    if (map[text]) {
                        return NodeFilter.FILTER_ACCEPT;
                    }
                    return NodeFilter.FILTER_REJECT;
                }
            }
        );

        let node;
        const nodes = [];

        while (node = walker.nextNode()) {
            nodes.push(node);
        }

        nodes.forEach(function(textNode) {
            const currentText = textNode.nodeValue.trim();
            if (map[currentText]) {
                textNode.nodeValue = textNode.nodeValue.replace(currentText, map[currentText]);
            }
        });
    }

    function applyLanguage(isBalochi) {
        if (isBalochi) {
            replaceTextInPage(enToBal);
        } else {
            replaceTextInPage(balToEn);
        }
    }

    let tries = 0;
    const timer = setInterval(function() {
        const toggle = document.getElementById("ui-language-toggle");

        if (!toggle) {
            tries += 1;

            if (tries > 50) {
                clearInterval(timer);
            }

            return;
        }

        clearInterval(timer);

        toggle.addEventListener("change", function() {
            applyLanguage(toggle.checked);
        });

        setInterval(function() {
            if (toggle.checked) {
                replaceTextInPage(enToBal);
            }
        }, 500);

    }, 200);
}

setTimeout(setupNeurolingoLanguageToggle, 600);
"""


with gr.Blocks(
    title="Neurolingo",
    theme=gr.themes.Soft(),
    css=custom_css,
    js=custom_js
) as demo:

    if os.path.exists(LOGO_PATH):
        logo_base64 = image_to_base64(LOGO_PATH)
        logo_html = f'<img id="logo" src="data:image/png;base64,{logo_base64}" alt="Neurolingo Logo">'
    else:
        logo_html = '<div id="logo" style="display:flex;align-items:center;justify-content:center;color:#38bdf8;font-weight:900;">NL</div>'

    gr.HTML(
        f"""
        <div id="hero">
            <div id="brand">
                {logo_html}
                <div>
                    <h1 id="main-title">Neurolingo</h1>
                    <div id="subtitle">A Natural Language Translator from English to Balochi</div>
                </div>
            </div>

            <div id="hero-right">
                <div id="chip">Speech-to-Speech Translator</div>

                <div id="language-toggle-box">
                    <span class="toggle-text">English</span>
                    <label class="switch">
                        <input id="ui-language-toggle" type="checkbox">
                        <span class="slider"></span>
                    </label>
                    <span class="toggle-text">بلوچی</span>
                </div>
            </div>
        </div>
        """
    )

    with gr.Group(elem_id="system-card"):

        with gr.Row(equal_height=True):
            with gr.Column(scale=1):
                input_audio = gr.Audio(
                    sources=["microphone", "upload"],
                    type="filepath",
                    label="English Speech",
                    elem_id="input-audio"
                )

            with gr.Column(scale=1):
                output_audio = gr.Audio(
                    label="Balochi Speech",
                    type="filepath",
                    elem_id="output-audio"
                )

        with gr.Row(elem_id="bottom-action-row"):
            with gr.Column(scale=1, elem_id="translate-column"):
                translate_button = gr.Button(
                    "Translate to Balochi Speech",
                    variant="primary",
                    elem_id="translate-main-button"
                )

    translate_button.click(
        fn=translate_speech,
        inputs=input_audio,
        outputs=output_audio
    )


if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)