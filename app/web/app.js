const sendBtn = document.getElementById("sendBtn");
const promptEl = document.getElementById("prompt");
const resultEl = document.getElementById("result");

sendBtn.addEventListener("click", async () => {
  const user_prompt = promptEl.value.trim();

  if (!user_prompt) {
    resultEl.textContent = "Lütfen bir prompt gir.";
    return;
  }

  sendBtn.disabled = true;
  resultEl.textContent = "İstek gönderiliyor...";

  try {
    const response = await fetch("/api/agent/generate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        user_prompt,
        answers: {}
      })
    });

    const data = await response.json();

    if (!response.ok) {
      resultEl.textContent = JSON.stringify(
        { error: true, status: response.status, data },
        null,
        2
      );
      return;
    }

    resultEl.textContent = JSON.stringify(data, null, 2);
  } catch (error) {
    resultEl.textContent = `Hata: ${error.message}`;
  } finally {
    sendBtn.disabled = false;
  }
});
