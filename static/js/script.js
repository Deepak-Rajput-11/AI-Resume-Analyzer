const form = document.querySelector("form");
const resultsDiv = document.getElementById("results");
const submitButton = form.querySelector("button[type='submit']");

const resumeInput = document.getElementById("resume");
const fileName = document.getElementById("file-name");
const fileStatus = document.getElementById("file-status");

resumeInput.addEventListener("change", function () {
  const file = this.files[0];

  if (file) {
    fileName.textContent = file.name;
    fileStatus.textContent = "PDF selected successfully";
    fileStatus.classList.add("file-selected");
  } else {
    fileName.textContent = "Choose your PDF resume";
    fileStatus.textContent = "PDF format only";
    fileStatus.classList.remove("file-selected");
  }
});

function escapeHTML(value) {
  return String(value).replace(/[&<>"']/g, (character) => {
    const entities = {
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;",
    };

    return entities[character];
  });
}

function createScoreCard(title, value) {
  const score = Math.max(0, Math.min(100, Number(value) || 0));

  return `
    <div class="score-card">
      <h3>${title}</h3>
      <p class="score-value">${score}%</p>
      <div class="score-bar">
        <div class="score-fill" style="width: ${score}%"></div>
      </div>
    </div>
  `;
}

function createCategorizedSkills(categories, emptyMessage) {
  const entries = Object.entries(categories || {});

  if (!entries.length) {
    return `<p>${emptyMessage}</p>`;
  }

  return entries
    .map(([category, skills]) => {
      return `
        <div class="skill-category">
          <h4>${escapeHTML(category)}</h4>
          <div class="skill-list">
            ${skills
              .map((skill) => `<span>${escapeHTML(skill)}</span>`)
              .join("")}
          </div>
        </div>
      `;
    })
    .join("");
}

form.addEventListener("submit", function (event) {
  event.preventDefault();

  const resume = resumeInput.files[0];
  const jd_text = document.getElementById("jd_text").value;

  if (!resume) {
    resultsDiv.innerHTML = "<p>Please upload a resume.</p>";
    return;
  }

  if (!jd_text.trim()) {
    resultsDiv.innerHTML = "<p>Please enter a job description.</p>";
    return;
  }

  const formData = new FormData();

  formData.append("resume", resume);
  formData.append("jd_text", jd_text);

  submitButton.disabled = true;
  submitButton.textContent = "Analyzing...";
  resultsDiv.innerHTML = "<p>Analyzing your resume, please wait...</p>";

  fetch("/analyze", {
    method: "POST",
    body: formData,
  })
    .then((response) => {
      if (!response.ok) {
        return response.text().then((message) => {
          throw new Error(message);
        });
      }

      return response.json();
    })
    .then((data) => {
      const suggestions = data.suggestions || [];

      resultsDiv.innerHTML = `
        <div class="results-header">
          <h2>Analysis Results</h2>
          <p>Here's how your resume compares with the job description.</p>
        </div>

        <div class="score-grid">
          ${createScoreCard("Skill Match", data.match_percentage)}
          ${createScoreCard("Text Similarity", data.text_similarity)}
          ${createScoreCard("Semantic Similarity", data.semantic_similarity)}
        </div>

        <div class="skill-groups">

          <div class="skill-card">
            <h3>Matching Skills</h3>
            ${createCategorizedSkills(
              data.categorized_matching_skills,
              "No matching skills found.",
            )}
          </div>

          <div class="skill-card">
            <h3>Missing Skills</h3>
            ${createCategorizedSkills(
              data.categorized_missing_skills,
              "No missing skills found.",
            )}
          </div>

        </div>

        <div class="suggestions-card">
          <h3>Improvement Suggestions</h3>
          ${
            suggestions.length
              ? `<ul>${suggestions.map((suggestion) => `<li>${escapeHTML(suggestion)}</li>`).join("")}</ul>`
              : "<p>No improvement suggestions at the moment.</p>"
          }
        </div>
      `;
    })
    .catch((error) => {
      resultsDiv.innerHTML = `<p>${escapeHTML(error.message)}</p>`;
    })
    .finally(() => {
      submitButton.disabled = false;
      submitButton.textContent = "Analyze Resume";
    });
});
