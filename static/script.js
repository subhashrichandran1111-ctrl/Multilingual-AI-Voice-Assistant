
let mediaRecorder;
let audioChunks = [];
let microphoneStream;

const recordButton = document.getElementById("recordButton");
const stopButton = document.getElementById("stopButton");
const statusText = document.getElementById("status");

recordButton.addEventListener("click", async () => {
    try {
        microphoneStream = await navigator.mediaDevices.getUserMedia({
            audio: true
        });

        audioChunks = [];

        let options = {};

        if (MediaRecorder.isTypeSupported("audio/webm;codecs=opus")) {
            options.mimeType = "audio/webm;codecs=opus";
        }

        mediaRecorder = new MediaRecorder(microphoneStream, options);

        mediaRecorder.ondataavailable = (event) => {
            if (event.data.size > 0) {
                audioChunks.push(event.data);
            }
        };

        mediaRecorder.onstop = async () => {
            const audioBlob = new Blob(audioChunks, {
                type: mediaRecorder.mimeType
            });

            microphoneStream.getTracks().forEach(track => track.stop());

            await sendAudioToServer(audioBlob);
        };

        mediaRecorder.start();

        recordButton.disabled = true;
        stopButton.disabled = false;
        statusText.textContent = "Recording... Speak now!";

    } catch (error) {
        statusText.textContent = "Microphone error: " + error.message;
    }
});

stopButton.addEventListener("click", () => {
    if (mediaRecorder && mediaRecorder.state === "recording") {
        mediaRecorder.stop();

        recordButton.disabled = false;
        stopButton.disabled = true;
        statusText.textContent = "Processing your speech...";
    }
});

async function sendAudioToServer(audioBlob) {
    const formData = new FormData();

    const language = document.getElementById("language").value;

    formData.append("audio", audioBlob, "recording.webm");
    formData.append("language", language);

    try {
        const response = await fetch("/process", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Something went wrong.");
        }

        document.getElementById("recognizedText").textContent =
            result.recognized_text;

        document.getElementById("aiResponse").textContent =
            result.ai_response;

        const audioPlayer = document.getElementById("responseAudio");
        audioPlayer.src = result.audio_url;
        audioPlayer.load();

        statusText.textContent = "Response generated successfully!";

    } catch (error) {
        statusText.textContent = "Error: " + error.message;
    }
}

document.getElementById("resetButton").addEventListener("click", async () => {
    try {
        const response = await fetch("/reset", {
            method: "POST"
        });

        const result = await response.json();

        document.getElementById("recognizedText").textContent =
            "Your recognized speech will appear here.";

        document.getElementById("aiResponse").textContent =
            "Your AI response will appear here.";

        const audioPlayer = document.getElementById("responseAudio");
        audioPlayer.pause();
        audioPlayer.removeAttribute("src");
        audioPlayer.load();

        statusText.textContent = result.message;

    } catch (error) {
        statusText.textContent = "Could not reset conversation.";
    }
});
