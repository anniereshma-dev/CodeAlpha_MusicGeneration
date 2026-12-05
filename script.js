
const generateBtn = document.getElementById("generateBtn");
const musicOutput = document.getElementById("musicOutput");
const musicMood = document.getElementById("musicMood");

generateBtn.addEventListener("click", async function () {

    generateBtn.disabled = true;
    generateBtn.textContent = "Generating your music... 🎵";

    musicOutput.innerHTML = "✨ ISAI is composing your melody...";

    try {
        const response = await fetch("http://127.0.0.1:5000/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                mood: musicMood.value
            })
        });

        if (!response.ok) {
            throw new Error("Music generation failed");
        }

        const audioBlob = await response.blob();
        const audioURL = URL.createObjectURL(audioBlob);

        musicOutput.innerHTML = `
            <h3>🎶 Your music is ready!</h3>
            <audio controls src="${audioURL}"></audio>
            <br>
            <a href="${audioURL}" download="ISAI_music.wav">
                Download Your Music
            </a>
        `;

    } catch (error) {
        musicOutput.innerHTML =
            "❌ Unable to generate music. Please check whether the ISAI server is running.";

        console.error(error);
    }

    generateBtn.disabled = false;
    generateBtn.textContent = "✨ Generate Music";
});
