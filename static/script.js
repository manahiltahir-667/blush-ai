// ==========================================
// BLUSH AI — DOCUMENT ASSISTANT
// Frontend functionality
// ==========================================


// ELEMENTS

const fileInput = document.getElementById("fileInput");
const browseBtn = document.getElementById("browseBtn");
const dropZone = document.getElementById("dropZone");
const uploadMessage = document.getElementById("uploadMessage");

const uploadSection = document.getElementById("uploadSection");
const workspaceSection = document.getElementById("workspaceSection");

const documentName = document.getElementById("documentName");
const documentPages = document.getElementById("documentPages");

const chatForm = document.getElementById("chatForm");
const questionInput = document.getElementById("questionInput");
const chatMessages = document.getElementById("chatMessages");

const summarizeBtn = document.getElementById("summarizeBtn");
const summaryTool = document.getElementById("summaryTool");
const summaryResult = document.getElementById("summaryResult");

const newUploadBtn = document.getElementById("newUploadBtn");
const newDocumentBtn = document.getElementById("newDocumentBtn");
const homeNav = document.getElementById("homeNav");

const MAX_FILE_SIZE = 10 * 1024 * 1024;


// STATE

let isUploading = false;
let isAsking = false;
let isSummarizing = false;


// ==========================================
// HELPERS
// ==========================================

function isWorkspaceOpen() {
    return !workspaceSection.classList.contains("hidden");
}

function scrollToTop() {
    window.scrollTo({ top: 0, behavior: "smooth" });
}

function showUploadMessage(message, isError = false) {
    uploadMessage.textContent = message;
    uploadMessage.classList.toggle("error", isError);
}


// ==========================================
// UPLOAD
// ==========================================

browseBtn.addEventListener("click", () => fileInput.click());

fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    if (file) uploadDocument(file);
});

dropZone.addEventListener("dragover", (event) => {
    event.preventDefault();
    dropZone.classList.add("drag-over");
});

dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("drag-over");
});

dropZone.addEventListener("drop", (event) => {
    event.preventDefault();
    dropZone.classList.remove("drag-over");

    const file = event.dataTransfer.files[0];
    if (file) uploadDocument(file);
});


async function uploadDocument(file) {

    if (isUploading) return;

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        showUploadMessage("Select a PDF file.", true);
        return;
    }

    if (file.size > MAX_FILE_SIZE) {
        showUploadMessage("File is too large. The maximum size is 10 MB.", true);
        return;
    }

    isUploading = true;
    showUploadMessage("Uploading and reading your document...");

    const formData = new FormData();
    formData.append("file", file);

    try {

        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.message || "Upload failed.");
        }

        documentName.textContent = result.filename;
        documentPages.textContent = `${result.page_count} pages`;

        chatMessages.replaceChildren();
        summaryResult.replaceChildren();
        summaryResult.classList.add("hidden");

        addMessage(
            "assistant",
            "Your document is ready. What would you like to know?"
        );

        showUploadMessage("");
        uploadSection.classList.add("hidden");
        workspaceSection.classList.remove("hidden");

        scrollToTop();

    } catch (error) {

        showUploadMessage(error.message, true);

    } finally {

        isUploading = false;
        fileInput.value = "";

    }
}


// ==========================================
// CHAT
// ==========================================

chatForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const question = questionInput.value.trim();

    if (!question || isAsking) return;

    questionInput.value = "";

    addMessage("user", question);

    await askQuestion(question);

});


async function askQuestion(question) {

    isAsking = true;

    const sendButton = chatForm.querySelector(".send-btn");
    sendButton.disabled = true;

    const loadingMessage = addMessage("assistant", "Reading the document...");

    try {

        const response = await fetch("/ask", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question })
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.message || "Could not get an answer.");
        }

        loadingMessage.textContent = result.answer;

    } catch (error) {

        loadingMessage.textContent = `Something went wrong: ${error.message}`;

    } finally {

        isAsking = false;
        sendButton.disabled = false;
        chatMessages.scrollTop = chatMessages.scrollHeight;
        questionInput.focus();

    }

}


function addMessage(sender, message) {

    const messageElement = document.createElement("div");

    messageElement.className =
        sender === "user"
            ? "message user-message"
            : "message assistant-message";

    const avatar = document.createElement("div");
    avatar.className = "message-avatar";
    avatar.textContent = sender === "user" ? "M" : "B";

    const content = document.createElement("div");
    content.className = "message-content";

    const paragraph = document.createElement("p");
    paragraph.textContent = message;

    content.appendChild(paragraph);
    messageElement.appendChild(avatar);
    messageElement.appendChild(content);

    chatMessages.appendChild(messageElement);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return paragraph;

}


// ==========================================
// SUGGESTED QUESTIONS
// ==========================================

document.querySelectorAll(".suggestion-btn").forEach((button) => {

    button.addEventListener("click", () => {

        const question = button.dataset.question;

        if (!question || isAsking) return;

        questionInput.value = question;
        chatForm.requestSubmit();

    });

});


// ==========================================
// SUMMARY
// ==========================================

async function generateSummary() {

    if (isSummarizing) return;

    if (!isWorkspaceOpen()) {
        showUploadMessage("Upload a document to generate a summary.", true);
        return;
    }

    isSummarizing = true;
    summaryTool.disabled = true;
    summarizeBtn.disabled = true;

    summaryResult.classList.remove("hidden");
    summaryResult.textContent = "Generating summary...";

    try {

        const response = await fetch("/summarize", { method: "POST" });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.message || "Could not summarize the document.");
        }

        summaryResult.textContent = result.summary;

    } catch (error) {

        summaryResult.textContent = `Something went wrong: ${error.message}`;

    } finally {

        isSummarizing = false;
        summaryTool.disabled = false;
        summarizeBtn.disabled = false;

    }

}

summarizeBtn.addEventListener("click", generateSummary);
summaryTool.addEventListener("click", generateSummary);


// ==========================================
// NAVIGATION
// ==========================================

function returnToUpload() {

    workspaceSection.classList.add("hidden");
    uploadSection.classList.remove("hidden");

    fileInput.value = "";
    showUploadMessage("");

    scrollToTop();

}

newUploadBtn.addEventListener("click", returnToUpload);
newDocumentBtn.addEventListener("click", returnToUpload);

homeNav.addEventListener("click", () => {

    if (isWorkspaceOpen()) {
        returnToUpload();
    } else {
        scrollToTop();
    }

});