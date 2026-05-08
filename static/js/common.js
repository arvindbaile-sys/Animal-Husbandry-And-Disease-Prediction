// ========== डार्क मोड टॉगल ==========
const darkToggle = document.getElementById('darkModeToggle');
if (darkToggle) {
    darkToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark-mode');
        localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
    });
    if (localStorage.getItem('darkMode') === 'true') {
        document.body.classList.add('dark-mode');
    }
}

// ========== निवडलेले जनावर राखणे ==========
let selectedAnimal = localStorage.getItem('selectedAnimal') || 'cow';

// ========== व्हॉइस सहाय्य ==========
if ('webkitSpeechRecognition' in window) {
    const recognition = new webkitSpeechRecognition();
    recognition.lang = 'mr-IN';
    recognition.continuous = false;
    window.startVoice = function() {
        recognition.start();
        recognition.onresult = (event) => {
            const spoken = event.results[0][0].transcript;
            alert(`🔊 आपण म्हणाला: "${spoken}"\n या विषयावरील माहिती तुम्हाला संबंधित पानावर मिळेल.`);
        };
        recognition.onerror = () => alert("माइक्रोफोनची परवानगी द्या.");
    };
} else {
    window.startVoice = () => alert("आपला ब्राउझर व्हॉइस सपोर्ट करत नाही. क्रोम वापरा.");
}