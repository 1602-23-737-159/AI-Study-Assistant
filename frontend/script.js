
const pdfFile = document.getElementById("pdfFile");
const uploadBtn = document.getElementById("uploadBtn");
const uploadStatus = document.getElementById("uploadStatus");

const questionInput = document.getElementById("questionInput");
const askBtn = document.getElementById("askBtn");
const chatBox = document.getElementById("chatBox");

let pdfUploaded = false;


// Display messages in chat
function addMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.style.marginBottom = "15px";
    messageDiv.style.padding = "12px";
    messageDiv.style.borderRadius = "8px";
    messageDiv.style.lineHeight = "1.6";
    messageDiv.style.whiteSpace = "pre-wrap";

    if (sender === "user") {
        messageDiv.style.background = "#e8e3ff";
    } else {
        messageDiv.style.background = "#ffffff";
    }

    const heading = document.createElement("strong");
    heading.textContent = sender === "user" ? "You: " : "AI Assistant: ";

    const content = document.createElement("span");
    content.textContent = message;

    messageDiv.appendChild(heading);
    messageDiv.appendChild(content);

    chatBox.appendChild(messageDiv);

    chatBox.scrollTop = chatBox.scrollHeight;

    return messageDiv;
}


// Upload PDF
uploadBtn.addEventListener("click", async () => {

    const file = pdfFile.files[0];

    if (!file) {
        uploadStatus.textContent = "Please select a PDF file.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadBtn.disabled = true;
    uploadStatus.textContent = "Uploading and processing PDF...";

    try {

        const response = await fetch("http://127.0.0.1:5000/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Upload failed");
        }

        pdfUploaded = true;

        uploadStatus.textContent =
            `Successfully uploaded! ${data.total_chunks} chunks indexed.`;

        addMessage(
            `PDF uploaded successfully: ${data.filename}`,
            "ai"
        );

    } catch (error) {

        uploadStatus.textContent = "Error: " + error.message;

    } finally {

        uploadBtn.disabled = false;

    }

});


// Ask question
async function askQuestion() {

    const question = questionInput.value.trim();

    if (!question) {
        return;
    }

    if (!pdfUploaded) {
        addMessage("Please upload a PDF before asking questions.", "ai");
        return;
    }

    addMessage(question, "user");

    questionInput.value = "";

    askBtn.disabled = true;

    const loadingMessage = addMessage(
        "Thinking...",
        "ai"
    );

    try {

        const response = await fetch("http://127.0.0.1:5000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to answer question");
        }

        loadingMessage.textContent = "";

        const answerHeading = document.createElement("strong");
        answerHeading.textContent = "AI Assistant: ";

        const answerText = document.createElement("p");
        answerText.textContent = data.answer;

        loadingMessage.appendChild(answerHeading);
        loadingMessage.appendChild(answerText);

        // Display source pages
        if (data.sources && data.sources.length > 0) {

            const sourceHeading = document.createElement("p");
            sourceHeading.textContent = "Sources:";
            sourceHeading.style.fontWeight = "bold";
            sourceHeading.style.marginTop = "10px";

            loadingMessage.appendChild(sourceHeading);

            data.sources.forEach((source) => {

                const sourceItem = document.createElement("p");

                sourceItem.textContent =
                    `Page ${source.page}`;

                sourceItem.style.fontSize = "13px";
                sourceItem.style.color = "#4936a5";

                loadingMessage.appendChild(sourceItem);

            });

        }

    } catch (error) {

        loadingMessage.textContent = "Error: " + error.message;

    } finally {

        askBtn.disabled = false;

    }

}


// Ask button
askBtn.addEventListener("click", askQuestion);


// Press Enter to ask
questionInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter") {
        askQuestion();
    }

});
