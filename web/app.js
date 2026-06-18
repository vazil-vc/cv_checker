const form = document.querySelector("#analyzer-form");
const score = document.querySelector("#score");
const matchedList = document.querySelector("#matched-list");
const missingList = document.querySelector("#missing-list");

function renderKeywords(list, keywords) {
  list.innerHTML = "";
  list.classList.toggle("muted", keywords.length === 0);

  const items = keywords.length > 0 ? keywords : ["No keywords found"];
  for (const keyword of items) {
    const item = document.createElement("li");
    item.textContent = keyword;
    list.appendChild(item);
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const formData = new FormData(form);
  const payload = {
    resume: formData.get("resume"),
    jobDescription: formData.get("jobDescription"),
  };

  score.textContent = "...";

  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      throw new Error("Analysis failed");
    }

    const result = await response.json();
    score.textContent = `${result.score.toFixed(2)}%`;
    renderKeywords(matchedList, result.matchedKeywords);
    renderKeywords(missingList, result.missingKeywords);
  } catch (error) {
    score.textContent = "Error";
    renderKeywords(matchedList, []);
    renderKeywords(missingList, ["Please check the server and try again"]);
  }
});

